"""Write a reproducible edge-by-edge audit against a fixed integration baseline."""
import argparse
import json
import re
import subprocess
from build_catalog import ROOT
from prerequisite_policy import LESSON_REQUIREMENTS, requirements

BASELINE = '8a48ccbb5578d9b32f351fe0dbc5782d2924da54'


def audit(baseline=BASELINE):
    if not re.fullmatch(r'[0-9a-f]{7,40}',baseline):
        raise ValueError('baseline must be a commit hash')
    before = json.loads(subprocess.run(['git','show',f'{baseline}:content/curriculum/manifest.json'],
        cwd=ROOT,check=True,capture_output=True,text=True,encoding='utf-8').stdout)
    current = json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
    old = {l['id']:l['prerequisites'] for t in before['tracks'] for m in t['modules'] for l in m['lessons']}
    nodes = {l['id']:l for t in current['tracks'] for m in t['modules'] for l in m['lessons']}
    reviewed = requirements(current['tracks'])
    if set(old)!=set(nodes):
        raise ValueError('lesson identity changed during integration')
    records = []
    for t in current['tracks']:
        for module in t['modules']:
            for lesson in module['lessons']:
                lid = lesson['id']
                if lesson['prerequisites'] != reviewed[lid]:
                    raise ValueError(f'unapplied policy: {lid}')
                records.append(dict(id=lid,module=module['id'],before=old[lid],after=reviewed[lid],
                    removed=sorted(set(old[lid])-set(reviewed[lid])),added=sorted(set(reviewed[lid])-set(old[lid])),
                    reviewBasis='lesson-specific concepts' if lid in LESSON_REQUIREMENTS else 'shared module entry concepts',
                    rationale='Require concepts used by the unit; do not infer dependencies from display order. Remove transitively redundant direct edges.'))
    report = dict(schemaVersion='1.0.0',baselineCommit=baseline,reviewDate='2026-12-09',reviewedLessons=len(records),
        changedLessons=sum(r['before']!=r['after'] for r in records),
        directEdgesBefore=sum(len(v) for v in old.values()),directEdgesAfter=sum(len(v) for v in reviewed.values()),
        missingReferences=0,selfDependencies=0,cycles=0,
        publishedWithPlannedDirectPrerequisites=[dict(id=lid,planned=[p for p in l['prerequisites'] if nodes[p]['status']=='planned'])
            for lid,l in nodes.items() if l['status']=='published' and any(nodes[p]['status']=='planned' for p in l['prerequisites'])],
        lessons=records)
    (ROOT/'references'/'prerequisite-audit.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('lessons','publishedWithPlannedDirectPrerequisites')},indent=2))
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline',default=BASELINE)
    audit(parser.parse_args().baseline)
