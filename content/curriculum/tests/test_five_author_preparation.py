"""Read-only ownership, archive quarantine and coordinated-set gates."""
import copy
import zipfile
import pytest
from import_author_package import ROOT, load, read_archive, MAX_MEMBER
from prepare_five_authors import ownership, inspect_archive
from plan_five_author_imports import coverage
from validate_interactions import PRESETS,check_sidecar


def final_set():
    owners=ownership(load(ROOT/'manifest.json'))
    packages=[{'authorId':author,'lessons':[{'id':lid} for lid in ids]} for author,ids in owners.items()]
    return packages,owners


def test_manifest_ownership_is_exact_and_nonoverlapping():
    packages,owners=final_set()
    assert list(map(len,owners.values()))==[53,52,63,62,55]
    coverage(packages,owners)


def test_only_confirmed_frontend_presets_are_accepted():
    assert len(PRESETS)==42 and 'numpy-broadcasting' in PRESETS
    lesson={'id':'fixture','status':'published'}
    block={'id':'model','kind':'experiment','title':'A registered model','preset':'numpy-broadcasting','instructions':'Inspect the registered shape mechanism.'}
    data={'schemaVersion':'1.0.0','lessonId':'fixture','blocks':[block]}
    check_sidecar(data,lesson,'# Fixture')
    block['preset']='author-invented-executable-model'
    with pytest.raises(AssertionError,match='unsupported experiment'):check_sidecar(data,lesson,'# Fixture')


@pytest.mark.parametrize('kind',['missing-author','partial-author-four','duplicate-author','duplicate-lesson','wrong-owner'])
def test_partial_or_ambiguous_final_sets_are_blocked(kind):
    packages,owners=final_set()
    if kind=='missing-author':packages.pop()
    elif kind=='partial-author-four':packages[3]['lessons']=packages[3]['lessons'][:29]
    elif kind=='duplicate-author':packages[4]=copy.deepcopy(packages[0])
    elif kind=='duplicate-lesson':packages[0]['lessons'][-1]=packages[0]['lessons'][0]
    else:packages[0]['lessons'][0]=packages[4]['lessons'][0]
    with pytest.raises(ValueError):coverage(packages,owners)


def test_audit_quarantines_large_asset_without_weakening_import_limit(tmp_path):
    path=tmp_path/'original.zip'
    with zipfile.ZipFile(path,'w') as archive:
        archive.writestr('lesson.txt','safe metadata')
        archive.writestr('evidence/assets/chart.html',b'x'*(MAX_MEMBER+1))
    before=path.read_bytes()
    with pytest.raises(ValueError,match='member too large'):read_archive(path,require_package=False)
    files,assets=inspect_archive(path)
    assert files=={'lesson.txt':b'safe metadata'} and len(assets)==1
    assert assets[0]['bytes']==MAX_MEMBER+1 and path.read_bytes()==before
    bounded=tmp_path/'bounded.zip'
    with zipfile.ZipFile(bounded,'w') as archive:archive.writestr('lesson.txt','safe metadata')
    with pytest.raises(ValueError,match='missing package.json'):read_archive(bounded)


def test_audit_still_rejects_escaping_or_oversized_source(tmp_path):
    path=tmp_path/'bad.zip'
    with zipfile.ZipFile(path,'w') as archive:archive.writestr('../lesson.mdx','escape')
    with pytest.raises(ValueError):inspect_archive(path)
    with zipfile.ZipFile(path,'w') as archive:archive.writestr('lesson.mdx',b'x'*(MAX_MEMBER+1))
    with pytest.raises(ValueError,match='oversized source'):inspect_archive(path)
