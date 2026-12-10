"""Validate exact interaction-v1 authoring data, fence ranges and honest review evidence."""
import argparse
import ast
import hashlib
import re
import sys
from lesson_upgrade_tools import ROOT,INDEX,fences,nodes,read_json,write_json

registry=read_json(ROOT/'references/confirmed-experiment-presets.json')
assert registry['schemaVersion']=='1.0.0' and re.fullmatch('[a-f0-9]{40}',registry['sourceCommit']),'invalid confirmed preset provenance'
assert re.fullmatch('[a-f0-9]{64}',registry['sourceSha256']),'invalid confirmed registry checksum'
assert isinstance(registry['presetIds'],list) and len(registry['presetIds'])==len(set(registry['presetIds'])),'duplicate confirmed preset'
assert all(isinstance(p,str) and re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*',p) for p in registry['presetIds']),'invalid confirmed preset ID'
PRESETS=set(registry['presetIds'])


def exact(value,keys):
    assert isinstance(value,dict) and set(value)==set(keys),'unexpected or missing interaction fields'


def nonempty(value):
    assert isinstance(value,str) and value.strip(),'expected nonempty text'


def check_sidecar(data,lesson,source):
    exact(data,['schemaVersion','lessonId','blocks'])
    assert data['schemaVersion']=='1.0.0' and data['lessonId']==lesson['id'],'sidecar identity/version'
    assert lesson['status']=='published','interaction references unpublished lesson'
    assert isinstance(data['blocks'],list),'blocks must be a list'
    ids=set(); parsed=fences(source)
    for block in data['blocks']:
        assert isinstance(block,dict),'invalid block'
        nonempty(block.get('id')); assert block['id'] not in ids,'duplicate block ID'; ids.add(block['id'])
        kind=block.get('kind')
        if kind=='derivation':
            exact(block,['id','kind','title','steps']); nonempty(block['title'])
            assert isinstance(block['steps'],list) and block['steps'],'empty derivation'
            for step in block['steps']:
                exact(step,['latex','explanation']); nonempty(step['latex']); nonempty(step['explanation'])
        elif kind=='codeWalkthrough':
            exact(block,['id','kind','title','fenceIndex','steps']); nonempty(block['title'])
            index=block['fenceIndex']; assert type(index) is int and 0<=index<len(parsed),'invalid fenceIndex'
            lines=parsed[index][1].splitlines(); assert block['steps'],'empty code walkthrough'
            for step in block['steps']:
                exact(step,['lineStart','lineEnd','explanation'])
                assert type(step['lineStart']) is int and type(step['lineEnd']) is int,'line indices must be integers'
                assert 1<=step['lineStart']<=step['lineEnd']<=len(lines),'walkthrough line range outside fence'
                nonempty(step['explanation'])
        elif kind=='experiment':
            exact(block,['id','kind','title','preset','instructions']); nonempty(block['title']); nonempty(block['instructions'])
            assert block['preset'] in PRESETS,'unsupported experiment preset'
        elif kind=='knowledgeCheck':
            exact(block,['id','kind','prompt','options','correctIndex','explanation'])
            nonempty(block['prompt']); nonempty(block['explanation'])
            assert isinstance(block['options'],list) and len(block['options'])>=2,'knowledge-check options'
            for option in block['options']: nonempty(option)
            assert len(set(block['options']))==len(block['options']),'duplicate answer options'
            index=block['correctIndex']; assert type(index) is int and 0<=index<len(block['options']),'invalid correctIndex'
        else: raise AssertionError('unsupported interaction kind')
    return parsed


def validate():
    catalog=nodes(); count=0; kinds={}
    directory=ROOT/'interactions'
    for path in sorted(directory.glob('*.json')) if directory.exists() else []:
        assert path.stem in catalog,'unknown lesson ID'
        lesson=catalog[path.stem]; source=(ROOT/lesson['path']).read_text(encoding='utf-8'); data=read_json(path)
        parsed=check_sidecar(data,lesson,source)
        for language,code in parsed:
            if language.split(' ',1)[0]=='python': ast.parse(code)
        for block in data['blocks']: kinds[block['kind']]=kinds.get(block['kind'],0)+1
        count+=1
    return dict(lessonsWithAuthoredSidecars=count,blocksByKind=kinds,browserVerified=0)


def record_execution():
    assert not (ROOT/"references/four-author-staging.json").exists(), "Use isolated Docker replay for staged specialist examples; host execution is forbidden."
    from validate import ExampleRunner
    index=read_json(INDEX); records=[]
    with ExampleRunner(300) as runner:
        for record in index['lessons']:
            bank=read_json(ROOT/record['examplesBank'])
            selected=[r for r in bank if r.get('lesson')==record['id'] and 'code' in r]
            assert len(selected)==len(record['exampleIds'])
            for item in selected:
                result=runner.run(item)
                assert result['stdout']==item['stdout'],item['id']+' stdout mismatch'
            records.append(dict(lessonId=record['id'],sourceSha256=hashlib.sha256((ROOT/record['path']).read_bytes()).hexdigest(),blocksExecuted=len(selected),exampleIds=[e['id'] for e in selected]))
    write_json(ROOT/'references'/'lesson-upgrade-execution.json',dict(schemaVersion='1.0.0',date='2026-12-09',interpreter=sys.version.split()[0],lessons=records,scope='Trusted core Python only; optional frameworks and browser interactions are not executed.'))


def build_tracker():
    reviews={r['id']:r for r in read_json(INDEX)['lessons']} if INDEX.exists() else {}
    receipt=ROOT/'references'/'lesson-upgrade-execution.json'
    evidence={r['lessonId']:r for r in read_json(receipt)['lessons']} if receipt.exists() else {}
    rows=[]
    for lid,lesson in nodes().items():
        review=reviews.get(lid); executed=evidence.get(lid)
        current=hashlib.sha256((ROOT/lesson['path']).read_bytes()).hexdigest() if review else None
        valid=bool(review and executed and executed['sourceSha256']==current and set(executed['exampleIds'])==set(review['exampleIds']))
        sidecar=ROOT/'interactions'/f'{lid}.json'
        data=read_json(sidecar) if sidecar.exists() else {'blocks':[]}
        kinds={b['kind'] for b in data['blocks']}
        rows.append(dict(lessonId=lid,contentPublished=lesson['status']=='published',educationalReview='complete' if review else 'pending',improved=bool(review),conceptualExplanation=review['conceptualExplanation'] if review else 'pending',mathematicalWalkthrough=review['mathematicalWalkthrough'] if review else 'pending',codeWalkthrough=review['codeWalkthrough'] if review else 'pending',executableExamplesValidated='validated' if valid else 'pending',interactiveConfigurationAuthored=bool(data['blocks']),interactiveExperimentDataAuthored='experiment' in kinds,exerciseQuality=review['exerciseQuality'] if review else 'pending',browserInteractionVerified='pending'))
    summary=dict(lessons=len(rows),published=sum(r['contentPublished'] for r in rows),educationallyReviewed=sum(r['educationalReview']=='complete' for r in rows),improved=sum(r['improved'] for r in rows),mathematicalWalkthroughs=sum(r['mathematicalWalkthrough']=='complete' for r in rows),codeWalkthroughs=sum(r['codeWalkthrough']=='complete' for r in rows),interactiveConfigurations=sum(r['interactiveConfigurationAuthored'] for r in rows),experimentsAuthored=sum(r['interactiveExperimentDataAuthored'] for r in rows),validatedExecution=sum(r['executableExamplesValidated']=='validated' for r in rows),browserVerified=0)
    write_json(ROOT/'quality-tracker.json',dict(schemaVersion='1.0.0',scope='All 285 IDs; pending means not educationally reviewed in this upgrade workflow. Authored sidecars do not certify frontend implementation.',summary=summary,lessons=rows))
    return summary


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('--execute',action='store_true'); args=parser.parse_args()
    report=validate()
    if args.execute: record_execution()
    print(report); print(build_tracker())
