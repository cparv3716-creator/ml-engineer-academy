"""Verify source-bound isolated results as data; never execute imported Python."""
from import_author_package import ROOT,load,digest,require
from staged_content_guard import verify
from lesson_upgrade_tools import fences


def validate(root=ROOT, *, prefix="four-author", expected_count=222):
    if not (root/f'references/{prefix}-staging.json').exists(): return None
    verify(root)
    acceptance=load(root/f'references/{prefix}-acceptance.json')['lessons']
    receipts=load(root/f'references/{prefix}-execution.json')
    runs={r['lessonId']:r for r in receipts['lessons']}
    bank=load(root/f'quizzes/{prefix}-examples.json')
    website={r['lessonId']:r for r in load(root/f'references/{prefix}-website-contract.json')}
    require(len(acceptance)==len(runs)==len(website)==expected_count,'isolated receipt coverage')
    checked=0
    for row in acceptance:
        lid=row['lessonId'];run=runs[lid];front=website[lid]
        require(run['passed'] is True and run['sourceSha256']==row['candidateSha256'],'stale/failed isolated receipt')
        require(front['passed'] is True and front['sourceSha256']==row['candidateSha256'] and front['sidecarSha256']==row['candidateSidecarSha256'],'stale frontend contract receipt')
        require(run['image']==receipts['image'] and run['image'].startswith('sha256:'),'image identity mismatch')
        examples={e['id']:e for e in bank if e['lesson']==lid}
        actual={e['id']:e for e in run['examples']}
        require(set(actual)==set(examples)==set(row['executionExampleIds']),'isolated example identity mismatch')
        for key,e in examples.items():
            result=actual[key]
            require(result['passed'] is True and result['codeSha256']==digest(e['code'].encode()),'isolated code receipt drift')
            require(result['stdout']==result['expectedStdout']==e['stdout'],'exact output receipt drift')
            require(result['error']==result['expectedError']==e.get('expectedError'),'intentional error receipt drift')
            checked+=1
        source=(root/row['path']).read_text(encoding='utf-8');parsed=fences(source)
        optional=row['optionalExamples']
        require({i for i,(lang,code) in enumerate(parsed) if lang.startswith('python ')}=={e['fenceIndex'] for e in optional},'optional execution boundary drift')
        for e in optional:
            require(e['independentlyExecuted'] is False and digest(parsed[e['fenceIndex']][1].encode())==e['codeSha256'],'optional code qualification drift')
    return {'lessons':expected_count,'isolatedCoreExamples':checked,'optionalExecutionClaimed':False}

if __name__=='__main__':print(validate())
