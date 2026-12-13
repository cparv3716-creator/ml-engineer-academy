"""Strict interaction-v1 data and honest coverage/rebuild boundaries."""
import copy
import json
import subprocess
from pathlib import Path
import pytest
from lesson_upgrade_tools import ROOT,INDEX,read_json,nodes,fences
from validate_interactions import check_sidecar,validate,build_tracker


@pytest.fixture
def example():
    lid='deep-learning-backpropagation-and-chain-rule'
    lesson=nodes()[lid]; source=(ROOT/lesson['path']).read_text(encoding='utf-8')
    return read_json(ROOT/'interactions'/f'{lid}.json'),lesson,source


def test_reference_and_whole_sidecar_collection_validate(example):
    assert check_sidecar(*example)
    assert validate()['lessonsWithAuthoredSidecars']>=1


@pytest.mark.parametrize('mutation', ['unknown_kind','duplicate_id','wrong_version','wrong_lesson','unsupported_preset','extra_config','negative_fence','boolean_fence','zero_line','reversed_lines','past_end','wrong_answer','boolean_answer'])
def test_invalid_interaction_contract_is_rejected(example,mutation):
    data,lesson,source=copy.deepcopy(example)
    walk=next(b for b in data['blocks'] if b['kind']=='codeWalkthrough')
    question=next(b for b in data['blocks'] if b['kind']=='knowledgeCheck')
    experiment=next(b for b in data['blocks'] if b['kind']=='experiment')
    if mutation=='unknown_kind': data['blocks'][0]['kind']='customExecutable'
    elif mutation=='duplicate_id': data['blocks'][1]['id']=data['blocks'][0]['id']
    elif mutation=='wrong_version': data['schemaVersion']='2.0.0'
    elif mutation=='wrong_lesson': data['lessonId']='invented-id'
    elif mutation=='unsupported_preset': experiment['preset']='unimplemented-network-playground'
    elif mutation=='extra_config': experiment['execute']='arbitrary()'
    elif mutation=='negative_fence': walk['fenceIndex']=-1
    elif mutation=='boolean_fence': walk['fenceIndex']=False
    elif mutation=='zero_line': walk['steps'][0]['lineStart']=0
    elif mutation=='reversed_lines': walk['steps'][0].update(lineStart=2,lineEnd=1)
    elif mutation=='past_end': walk['steps'][0]['lineEnd']=100000
    elif mutation=='wrong_answer': question['correctIndex']=len(question['options'])
    elif mutation=='boolean_answer': question['correctIndex']=True
    with pytest.raises(AssertionError): check_sidecar(data,lesson,source)


def test_walkthroughs_cover_actual_python_fences_and_all_meaningful_lines():
    for record in read_json(INDEX)['lessons']:
        source=(ROOT/record['path']).read_text(encoding='utf-8'); parsed=fences(source)
        sidecar=read_json(ROOT/'interactions'/f"{record['id']}.json")
        walks=[b for b in sidecar['blocks'] if b['kind']=='codeWalkthrough']
        for index,(language,code) in enumerate(parsed):
            if language.split(' ',1)[0]!='python': continue
            relevant=[b for b in walks if b['fenceIndex']==index]
            assert relevant,(record['id'],index,'missing code walkthrough')
            covered={line for block in relevant for step in block['steps'] for line in range(step['lineStart'],step['lineEnd']+1)}
            meaningful={i for i,line in enumerate(code.splitlines(),1) if line.strip()}
            assert meaningful<=covered,(record['id'],index,'unexplained code lines')


def test_manifest_and_publications_are_byte_identical_to_upgrade_baseline():
    result=subprocess.run(['git','show','a1ed20e:content/curriculum/manifest.json'],cwd=ROOT.parents[1],check=True,capture_output=True)
    actual = read_json(ROOT/'manifest.json')
    expected = json.loads(result.stdout)
    staged = ROOT/'references/four-author-staging.json'
    if staged.exists():
        allowed = set(read_json(staged)['newPublications'])
        assert len(allowed)==33
        assert {lid.split('-')[0] for lid in allowed}=={'ensembles','unsupervised','evaluation'}
        final = ROOT/'references/chatgpt3-staging.json'
        if final.exists():
            additional=set(read_json(final)['newPublications'])
            assert len(additional)==26 and allowed.isdisjoint(additional)
            assert {nodes()[lid]['path'].split('/')[1] for lid in additional}<={'mathematics','ml-foundations','dimensionality','supervised'}
            allowed |= additional
        changed = set()
        for track in expected['tracks']:
            for module in track['modules']:
                for lesson in module['lessons']:
                    if lesson['id'] in allowed:
                        assert lesson['status']=='planned'
                        lesson['status']='published'; changed.add(lesson['id'])
        assert changed==allowed
        assert actual==expected
    else:
        assert (ROOT/'manifest.json').read_bytes()==result.stdout


def test_tracker_does_not_confuse_authored_data_with_browser_evidence():
    tracker=read_json(ROOT/'quality-tracker.json')
    assert len(tracker['lessons'])==285
    assert {r['lessonId'] for r in tracker['lessons']}==set(nodes())
    assert tracker['summary']['published']==226
    assert tracker['summary']['browserVerified']==0
    assert all(r['browserInteractionVerified']=='pending' for r in tracker['lessons'])
    pending=[r for r in tracker['lessons'] if not r['improved']]
    assert all(r['educationalReview']=='pending' for r in pending)


def test_command_walkthroughs_do_not_count_as_mathematical_derivations():
    for record in read_json(INDEX)['lessons']:
        sidecar=read_json(ROOT/'interactions'/f"{record['id']}.json")
        has_derivation=any(b['kind']=='derivation' for b in sidecar['blocks'])
        assert (record['mathematicalWalkthrough']=='complete')==has_derivation,record['id']
