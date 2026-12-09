"""Execute explicitly reviewed author examples in a pinned local Docker image.

No host-Python fallback, repository mount, networking, image pull or credentials.
The image must contain Python and any reviewed dependencies in advance.
"""
import argparse
import json
import re
import subprocess
from pathlib import Path
from import_author_package import load, save, require, digest

HARNESS = '''import contextlib,io,json,sys
item=json.load(sys.stdin)
out=io.StringIO()
error=None
try:
    with contextlib.redirect_stdout(out):
        exec(compile(item['code'],'<reviewed-example>','exec'),{'__name__':'__main__'})
except BaseException as exc:
    error={'type':type(exc).__name__,'message':str(exc)}
result={'stdout':out.getvalue(),'error':error}
print(json.dumps(result))
'''


def reviewed(stage, review_path):
    report, review = load(stage / 'report.json'), load(review_path)
    require(review.get('archiveSha256') == report['archiveSha256'], 'review archive checksum mismatch')
    require(review.get('reviewer') and review['reviewer'] != report['authorId'], 'independent reviewer must differ from author')
    require(review.get('codeSecurityApproved') is True, 'review code before isolated execution')
    package = load(stage / 'incoming/package.json')
    for entry in package['lessons']:
        require(digest((stage / 'incoming' / entry['path']).read_bytes()) == entry['sha256'], 'staged source changed')
    # All incoming bytes are sealed, including assessments and executable registries.
    actual = {p.relative_to(stage / 'incoming').as_posix(): digest(p.read_bytes()) for p in (stage / 'incoming').rglob('*') if p.is_file()}
    require(review.get('files') == actual == report['incomingFileSha256'], 'review must seal every incoming file; restage modified candidates')
    return report, review, package


def run(stage, review_path, image):
    report, review, package = reviewed(stage, review_path)
    require(re.fullmatch(r'[a-zA-Z0-9./:_-]+@sha256:[a-f0-9]{64}', image), 'require pinned local image digest')
    results = []
    for entry in package['lessons']:
        for item in load(stage / 'incoming' / entry['examples']):
            # No author-controlled arguments enter the Docker command.
            import uuid
            container_name = 'academy-author-' + uuid.uuid4().hex
            command = ['docker', 'run', '--name', container_name, '--rm', '--pull=never', '--network=none', '--read-only', '--cap-drop=ALL',
                       '--security-opt=no-new-privileges', '--pids-limit=64', '--memory=512m', '--cpus=1',
                       '--user=65534:65534', '--tmpfs=/tmp:rw,noexec,nosuid,size=16m',
                       '--env=OPENBLAS_NUM_THREADS=1', '--env=OMP_NUM_THREADS=1',
                       '--log-driver=none', '-i', image, 'python', '-I', '-c', HARNESS]
            # stdout is bounded inside the container by its memory limit. Docker client
            # output goes to a temporary file rather than an unbounded host pipe.
            import tempfile
            try:
                with tempfile.TemporaryFile() as output, tempfile.TemporaryFile() as errors:
                    process = subprocess.run(command, input=json.dumps(item).encode(), stdout=output, stderr=errors, timeout=45)
                    require(process.returncode == 0, 'container failed; inspect pinned image/runtime (no host fallback)')
                    require(output.tell() <= 1024 * 1024 and errors.tell() <= 1024 * 1024, 'example output exceeded 1 MiB')
                    output.seek(0)
                    result = json.load(output)
            finally:
                subprocess.run(['docker', 'rm', '--force', container_name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=15)
            require(result == {'stdout': item['stdout'], 'error': item['expectedError']}, f'expected-output/error mismatch: {item["id"]}')
            results.append({'id': item['id'], 'lessonId': entry['id'], 'codeSha256': digest(item['code'].encode()), 'passed': True})
    receipt = {'schemaVersion': '1.0.0', 'archiveSha256': report['archiveSha256'], 'files': review['files'], 'image': image, 'status': 'passed', 'examples': results}
    save(stage / 'execution-validation.json', receipt)
    return receipt


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', type=Path)
    parser.add_argument('--review', type=Path, required=True)
    parser.add_argument('--image', required=True)
    args = parser.parse_args()
    print(json.dumps(run(args.stage, args.review, args.image), indent=2))
