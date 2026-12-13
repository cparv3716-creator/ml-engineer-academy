"""Apply the fully checked final ChatGPT 3 set on an isolated Git staging branch only.

Only ChatGPT 3 lesson sources are replaced; the accepted 222 sources are protected. All original bytes are journaled outside
the curriculum before replacing accepted sources and synchronizing metadata.
"""
import argparse
import ast
import base64
import json
import re
import subprocess
import sys
from pathlib import Path
from import_author_package import ROOT,load,save,digest,require
from author_import_transaction import write_atomic,save_journal,rollback
from prepare_five_authors import ownership,git_bytes
from lesson_upgrade_tools import fences
from validate_interactions import check_sidecar


def json_bytes(value):return (json.dumps(value,indent=2,ensure_ascii=False)+'\n').encode('utf-8')


def metadata_plan(directory, *, amend=False):
    from staged_content_guard import verify
    require(verify(ROOT), "verified accepted baseline required")
    prior_path=ROOT/"references/chatgpt3-staging.json"
    require(amend == prior_path.exists(), "use explicit amendment mode only after final import")
    prior_rows={r["lessonId"]:r for r in load(ROOT/"references/chatgpt3-acceptance.json")["lessons"]} if amend else {}
    plan=load(directory/'candidates.json');runs=load(directory/'execution-results.json')
    receipts={r['lessonId']:r for r in runs['lessons']};manifest=load(ROOT/'manifest.json');owners=ownership(manifest)
    target=set(owners['agent-03'])
    require(len(plan['lessons'])==63 and {r['lessonId'] for r in plan['lessons']}==target,'exact 63-lesson ChatGPT 3 coverage required')
    require(all(set(owners[a]).isdisjoint(target) for a in ('agent-01','agent-02','agent-04','agent-05')),'accepted four-author exclusion')
    nodes={l['id']:l for t in manifest['tracks'] for m in t['modules'] for l in m['lessons']}
    website=load(directory/'website-contract-results.json')
    require(len(website)==63 and {r['lessonId'] for r in website}==target and all(r['passed'] for r in website),'exact frontend contract gate')
    website_by_id={r['lessonId']:r for r in website}
    changes={};examples=[];rows=[]
    index=load(ROOT/'lesson-upgrades/index.json');by_id={r['id']:r for r in index['lessons']}
    new_publications=[]
    for entry in plan['lessons']:
        lid=entry['lessonId'];receipt=receipts.get(lid)
        require(receipt and receipt['passed'] is True and receipt['sourceSha256']==entry['candidateSha256'],f'execution gate failed: {lid}')
        require(receipt['registrySha256']==digest(json.dumps(entry['examples'],sort_keys=True).encode()),'stale registry execution receipt')
        source=(directory/'content/curriculum'/entry['path']).read_bytes()
        require(digest(source)==entry['candidateSha256'],'source changed after execution')
        node=nodes[lid];current=ROOT/node['path']
        require((digest(current.read_bytes()) if current.exists() else None)==(prior_rows[lid]['candidateSha256'] if amend else entry['originalCanonicalSha256']),'canonical source drift')
        require(node['path']==entry['path'],'path mismatch')
        if node['status']=='planned':
            require(lid in target and node['path'].split('/')[1] in {'mathematics','ml-foundations','dimensionality','supervised'},'unapproved publication')
            node['status']='published';new_publications.append(lid)
        require(node['status']=='published','unsupported publication status')
        side_path=directory/f'content/curriculum/interactions/{lid}.json'
        require(website_by_id[lid]['sourceSha256']==digest(source) and website_by_id[lid]['sidecarSha256']==digest(side_path.read_bytes()),'stale frontend validation receipt')
        side=load(side_path)
        check_sidecar(side,node,source.decode())
        require(len(side['blocks'])<=40,'frontend sidecar block limit')
        changes[node['path']]=source
        changes[f'lesson-upgrades/content/{lid}.mdx']=source
        changes[f'interactions/{lid}.json']=json_bytes(side)
        parsed=fences(source.decode())
        example_ids=[];stdouts=[]
        for example in entry['examples']:
            require(parsed[example['fenceIndex']]==('python',example['code']),'core fence/registry mismatch')
            imports=set()
            for n in ast.walk(ast.parse(example['code'])):
                if isinstance(n,ast.Import):imports.update(a.name.split('.')[0] for a in n.names)
                elif isinstance(n,ast.ImportFrom) and n.module:imports.add(n.module.split('.')[0])
            distributions={'sklearn':'scikit-learn','bs4':'beautifulsoup4','PIL':'pillow','imblearn':'imbalanced-learn'}
            dependencies=sorted(distributions.get(n,n) for n in imports if n not in sys.stdlib_module_names)
            record={k:v for k,v in example.items() if k in {'id','lesson','code','stdout','expectedError'}}
            record['dependencies']=dependencies;examples.append(record);example_ids.append(record['id']);stdouts.append(record['stdout'])
        kinds={b['kind'] for b in side['blocks']}
        by_id[lid]={'id':lid,'path':node['path'],'stage':'chatgpt3-staging','conceptualExplanation':'complete','mathematicalWalkthrough':'complete' if 'derivation' in kinds else 'not-applicable','codeWalkthrough':'complete','exerciseQuality':'authored-solutions-with-retained-regression-checks','examplesBank':'quizzes/chatgpt3-examples.json','exampleIds':example_ids,'stdouts':stdouts,'sourceSha256':entry['candidateSha256']}
        rows.append({k:v for k,v in entry.items() if k!='examples'}|{'decision':'accepted-author-primary-plus-retained-reviewed-reasoning','executionPassed':True,'executionExampleIds':example_ids,'optionalExamplesCertified':False,'candidateSidecarSha256':digest(changes[f'interactions/{lid}.json']),'canonicalTitle':node['title'],'prerequisites':node['prerequisites'],'reviewer':'Codex C','formalIndependentTeachingApproval':False})
    require(len(new_publications)==(0 if amend else 26),'expected exactly 26 initial publications, or zero during amendment')
    if amend:new_publications=load(prior_path)['newPublications']
    # Keep existing questions/assemblies and their IDs. Only execution records for
    # selected lessons move into the new exact-source registry.
    for path in (ROOT/'quizzes').glob('*.json'):
        bank=load(path)
        if not isinstance(bank,list):continue
        filtered=[r for r in bank if not ('code' in r and r.get('lesson') in target)]
        if filtered!=bank:changes[path.relative_to(ROOT).as_posix()]=json_bytes(filtered)
    changes['quizzes/chatgpt3-examples.json']=json_bytes(examples)
    # Add original backend questions only for the 26 newly published author 03 units.
    # Existing accepted four-author assessment records remain unchanged.
    for name in ('math-ml-topic.json','math-ml-exercises.json'):
        backend=json.loads(git_bytes('684bb2c','content/curriculum/quizzes/'+name))
        path=ROOT/'quizzes'/name
        bank=load(path);existing={r['id'] for r in bank}
        extra=[r for r in backend if r['lesson'] in new_publications and r['id'] not in existing]
        changes['quizzes/'+name]=json_bytes(bank+extra)
    for name, key in [('drafts/index.json', 'drafts'), ('drafts/examples.json', None), ('drafts/assessments.json', None)]:
        draft=load(ROOT/name)
        records=draft[key] if key else draft
        filtered=[r for r in records if r.get('id') not in new_publications and r.get('lesson') not in new_publications]
        if key: draft[key]=filtered
        else: draft=filtered
        if filtered!=records: changes[name]=json_bytes(draft)
    index['lessons']=sorted(by_id.values(),key=lambda r:r['id']);changes['lesson-upgrades/index.json']=json_bytes(index)
    changes['manifest.json']=json_bytes(manifest)
    for track in manifest['tracks']:
        if track['id'] in {'mathematics','ml-foundations','dimensionality','supervised'}:changes[f'tracks/{track["id"]}.json']=json_bytes(track)
    taxonomy=(ROOT/'taxonomy.md').read_text(encoding='utf-8')
    for lid in new_publications:taxonomy=re.sub(rf'(`{re.escape(lid)}`[^\n]*\()(planned|draft)(\))',r'\g<1>published\3',taxonomy)
    changes['taxonomy.md']=taxonomy.encode()
    changes['references/chatgpt3-execution.json']=json_bytes(runs)
    changes['references/chatgpt3-website-contract.json']=json_bytes(website)
    changes['references/chatgpt3-static-validation.json']=json_bytes([{k:v for k,v in r.items() if k!='fences'} for r in load(directory/'static-results.json')])
    changes['references/chatgpt3-acceptance.json']=json_bytes({'schemaVersion':'1.0.0','baseline':'69fc6e4','sourcePackages':plan['archives'],'lessons':rows,'chatgpt3Imported':True})
    changes['references/chatgpt3-staging.json']=json_bytes({'schemaVersion':'1.0.0','baseline':'69fc6e4','lessonIds':sorted(target),'newPublications':sorted(new_publications),'image':runs['image'],'formalReleaseApproved':False,'coreRegistrySha256':digest(changes['quizzes/chatgpt3-examples.json']),'baselineSourceHashes':load(ROOT/'references/four-author-staging.json')['chatgpt3SourceHashes']})
    require(all(not name.startswith(('lessons/','interactions/','lesson-upgrades/content/')) or Path(name).stem in target for name in changes),'non-owned source write blocked')
    require(all(l['status']=='published' for l in nodes.values()),'final publication completeness')
    return changes


def apply(directory,journal, *, amend=False):
    branch=subprocess.check_output(['git','branch','--show-current'],cwd=ROOT.parents[1],text=True).strip()
    require(branch=='codex/four-author-staging','apply only on the named staging branch')
    require(not journal.exists() and not journal.resolve().is_relative_to(ROOT.resolve()),'new external recovery journal required')
    changes=metadata_plan(directory,amend=amend);records=[]
    for name,data in changes.items():
        path=ROOT/name;before=path.read_bytes() if path.exists() else None
        records.append({'path':name,'before':base64.b64encode(before).decode() if before is not None else None,'beforeSha256':digest(before) if before is not None else None,'afterSha256':digest(data)})
    save_journal(journal,{'schemaVersion':'1.0.0','status':'prepared','changes':records})
    try:
        for name,data in changes.items():write_atomic(ROOT/name,data)
        subprocess.run([sys.executable,str(ROOT/'scripts/validate.py')],cwd=ROOT,check=True)
        subprocess.run(['node',str(ROOT/'scripts/check-mdx.mjs')],cwd=ROOT,check=True)
    except BaseException:
        rollback(journal);raise
    state=load(journal);state['status']='applied';save_journal(journal,state)
    print(f'Applied {len(changes)} files on {branch}; journal {journal}')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('directory',type=Path);parser.add_argument('--apply',action='store_true');parser.add_argument('--amend',action='store_true');parser.add_argument('--journal',type=Path);args=parser.parse_args()
    if args.apply:
        require(args.journal is not None,'external journal required');apply(args.directory,args.journal,amend=args.amend)
    else:
        changes=metadata_plan(args.directory,amend=args.amend);print(json.dumps({'mode':'dry-run','files':sorted(changes),'count':len(changes)},indent=2))
