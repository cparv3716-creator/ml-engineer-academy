"""Prepare external four-author candidates; no canonical writes or author execution.

Keep incoming fence order/code bytes, canonical identity, legacy worked reasoning,
assessment objectives and independently exercised regression labs. Runtime checks
are performed separately before any candidate can be applied.
"""
import argparse
import ast
import json
import re
from pathlib import Path
from import_author_package import ROOT,load,save,digest,require
from prepare_five_authors import inspect_archive,ownership,git_bytes,execution_records
from lesson_upgrade_tools import fences
from lesson_structure import objective_ids
from guided_code import walkthrough as statement_walkthrough

PACKAGES={
 'agent-01':'agent-01/ml-engineer-academy-chatgpt1-complete.zip',
 'agent-02':'agent-02/ml-engineer-academy-chatgpt2-complete.zip',
 'agent-04':'agent-04/ML_Engineer_Academy_ChatGPT4_Complete_62_Lessons.zip',
 'agent-05':'agent-05/ML-Engineer-Academy-ChatGPT5-Complete.zip'}
NATIVE={'torch','tensorflow','keras','transformers','sentence_transformers','spacy','nltk','xgboost','lightgbm','catboost','gym','gymnasium','umap','optuna','mlflow','dvc','fastapi','uvicorn','pydantic','airflow','prefect','boto3','azure','google','onnx','faiss','datasets','peft','bitsandbytes','nbformat','nbclient','venv','gensim'}


def complete_walkthroughs(source,sidecar):
    """Retain authored explanations and fill only uncovered source context."""
    parsed=fences(source)
    for index,(language,code) in enumerate(parsed):
        if language.split(' ',1)[0] not in ('python','py'):continue
        block=next((b for b in sidecar['blocks'] if b['kind']=='codeWalkthrough' and b['fenceIndex']==index),None)
        if block is None:
            block={'id':'source-context-'+str(index),'kind':'codeWalkthrough','title':'Follow the displayed source','fenceIndex':index,'steps':[]};sidecar['blocks'].append(block)
        covered={i for s in block['steps'] for i in range(s['lineStart'],s['lineEnd']+1)}
        missing=[s for s in statement_walkthrough(code) if s['lineStart'] not in covered]
        groups=[]
        for step in missing:
            if groups and step['lineStart']==groups[-1][-1]['lineEnd']+1:groups[-1].append(step)
            else:groups.append([step])
        for group in groups:
            descriptions=list(dict.fromkeys(s['explanation'] for s in group))
            block['steps'].append({'lineStart':group[0]['lineStart'],'lineEnd':group[-1]['lineEnd'],'explanation':('Source context: '+' '.join(descriptions))[:3900]})
        block['steps'].sort(key=lambda s:(s['lineStart'],s['lineEnd']))
        require(len(block['steps'])<=40,'walkthrough exceeds frontend step limit; curate manually')
    return sidecar


def escape_text(text):
    # Protect inline code, math and ordinary explicit autolinks before escaping
    # prose-only MDX metacharacters. No JavaScript or HTML allowance is added.
    protected=re.compile(r'(`+)([^`]*?)\1|\$\$[\s\S]*?\$\$|(?<!\$)\$(?!\$)[^$]*?\$(?!\$)|<https?://[^>]+>')
    def escape_chunk(value):
        return re.sub(r'(?<!\\)([{}])',lambda m:'\\'+m[1],value).replace('<','&lt;')
    out=[];cursor=0
    for match in protected.finditer(text):
        out.append(escape_chunk(text[cursor:match.start()]))
        out.append(match.group());cursor=match.end()
    out.append(escape_chunk(text[cursor:]))
    return ''.join(out)


def safe_prose(source):
    pattern=re.compile(r'^```[^\n]*\n.*?^```[ \t]*$',re.M|re.S)
    out=[];cursor=0
    for match in pattern.finditer(source):
        out.append(escape_text(source[cursor:match.start()]));out.append(match.group());cursor=match.end()
    out.append(escape_text(source[cursor:]));return ''.join(out)


def runtime_reason(code,record):
    tree=ast.parse(code)
    imports={n.name.split('.')[0] for node in ast.walk(tree) if isinstance(node,(ast.Import,ast.ImportFrom)) for n in (node.names if isinstance(node,ast.Import) else [ast.alias(name=node.module or '')])}
    native=imports&NATIVE
    if native:return 'Optional native/framework environment: '+', '.join(sorted(native))
    if imports&{'subprocess','socket','multiprocessing'} or re.search(r'\b(exec|eval|compile|__import__)\s*\(',code):return 'Optional native process or dynamic-code demonstration; security review required before execution'
    if re.search(r'(requests\.(get|post|put|delete)|urlopen|\.from_pretrained|fetch_[a-z]|load_dataset|pip install|!pip)',code):return 'Optional external network/model/service or installation environment'
    deterministic_install_check='print(sys.version_info.major)' in code and 'Path(sys.executable).is_file()' in code
    if not deterministic_install_check and re.search(r'(sys\.(version|executable)|platform\.|os\.getcwd|\bid\(|\bhash\()',code):return 'Environment-dependent output; runtime identity/version is not a portable exact-output fixture'
    if record is None:return 'Independent execution pending: no source-matching expected-output evidence supplied'
    if record.get('captureWrapper'):return 'Optional fixture context required by author capture wrapper; not silently executed'
    return None


def expected_output(record):
    value=record.get('expectedStdout')
    if isinstance(record.get('expected'),dict):value=record['expected'].get('stdout',value)
    actual=record.get('actualStdout',record.get('stdout'))
    if isinstance(value,str):
        if isinstance(actual,str) and value.rstrip('\n')==actual.rstrip('\n'):return actual,'author value preserved; newline framing reconciled to pre-existing capture'
        return value,'author expected stdout recorded before independent execution'
    if isinstance(actual,str):return actual,'pre-existing author capture; independently reproduced output required'
    return None,'no exact expected output supplied'


def prepare(inbox,output,*,final_author=False):
    require(not output.exists(),'preserve existing candidate directory; use a new path')
    if final_author:
        from staged_content_guard import verify
        require(verify(ROOT),'verified four-author staging required')
        require(not (ROOT/'references/chatgpt3-staging.json').exists(),'final author is already applied; amend the reviewed external candidates instead')
        packages={'agent-03':'agent-03/ml-engineer-academy-chatgpt3-63-complete.zip'}
    else:
        require(not (ROOT/'references/four-author-staging.json').exists(),'candidate preparation requires the untouched baseline; preserve staged content')
        packages=PACKAGES
    manifest=load(ROOT/'manifest.json');owners=ownership(manifest)
    nodes={l['id']:l for t in manifest['tracks'] for m in t['modules'] for l in m['lessons']}
    legacy_examples=[]
    for path in (ROOT/'quizzes').glob('*.json'):
        data=load(path)
        if isinstance(data,list):legacy_examples.extend(r for r in data if 'code' in r)
    backend_examples=json.loads(git_bytes('684bb2c','content/curriculum/quizzes/math-ml-examples.json'))
    rows=[];archives=[];seen=set()
    for author,name in packages.items():
        archive=inbox/name;files,quarantine=inspect_archive(archive)
        raw_lessons={Path(p).stem:(p,b) for p,b in files.items() if p.endswith('.mdx')}
        require(set(raw_lessons)==set(owners[author]),f'exact final ownership missing for {author}')
        archives.append({'author':author,'path':str(archive),'sha256':digest(archive.read_bytes()),'lessons':len(raw_lessons),'quarantinedAssets':quarantine})
        for lid,(name,blob) in raw_lessons.items():
            require(lid not in seen,'duplicate delivery');seen.add(lid)
            lesson=nodes[lid];require(name=='content/curriculum/'+lesson['path'],'source path mismatch')
            raw=blob.decode('utf-8').replace('\r\n','\n');original=fences(raw)
            side=load_side= json.loads(files[f'content/curriculum/interactions/{lid}.json'])
            old_path=ROOT/lesson['path'];old=old_path.read_text(encoding='utf-8') if old_path.exists() else git_bytes('684bb2c','content/curriculum/'+lesson['path']).decode()
            old_side=load(ROOT/'interactions'/f'{lid}.json') if (ROOT/'interactions'/f'{lid}.json').exists() else {'blocks':[]}
            body=raw.split('\n---\n',1)[1]
            body=re.sub(r'^# .+$','# '+lesson['title'],body,count=1,flags=re.M)
            required=', '.join(f'`{p}`' for p in lesson['prerequisites']) or 'none'
            body=re.sub(r'Required lesson IDs:.*?\.',f'Required lesson IDs: {required}.',body,count=1)
            if f'Required lesson IDs: {required}.' not in body:body='\nRequired lesson IDs: '+required+'.\n'+body
            extra_ids=objective_ids(old)-objective_ids(body)
            if extra_ids:body+='\n## Retained assessment objectives\n\n'+'\n'.join(f'- Reproduce and explain this lesson\'s checked method. Objective ID: `{i}`.' for i in sorted(extra_ids))+'\n'
            # Retain reviewed numerical reasoning and assumptions; keep each
            # incoming fence in place. Supplement prose excludes duplicate code.
            sections=dict(re.findall(r'^## ([^\n]+)\n(.*?)(?=^## |\Z)',old,re.M|re.S))
            retained=[]
            for heading in ['Step-by-step derivation','Solved numerical example','Assumptions']:
                value=sections.get(heading,'')
                value=re.sub(r'^```[^\n]*\n.*?^```[ \t]*$','',value,flags=re.M|re.S).strip()
                if value and value not in body:retained.append('### '+heading+'\n\n'+value)
            if retained:body+='\n## Retained worked reasoning and checks\n\nThese additional worked checks preserve the reviewed curriculum\'s numerical assumptions and derivations. Compare their stated inputs with the author\'s examples; different fixtures can use different numbers.\n\n'+'\n\n'.join(retained)+'\n'
            source='---\nid: '+lid+'\ntitle: '+json.dumps(lesson['title'],ensure_ascii=False)+'\nstatus: published\n---\n'+safe_prose(body)
            require([c for _,c in fences(source)]==[c for _,c in original],'prose repair changed original fence code/order')
            records=execution_records(files,lid);examples=[];optional=[]
            # Label real runtime boundaries without altering source code or its
            # zero-based fence index. Exact portable fixtures remain plain Python.
            matches=list(re.finditer(r'^```([^\n]*)\n(.*?)^```[ \t]*$',source,re.M|re.S))
            replacements=[]
            for i,match in enumerate(matches):
                lang=match[1].strip();code=match[2].rstrip('\n')
                if lang not in ('python','py'):continue
                candidates=[r for _,r in records if r['source'].rstrip('\n')==code]
                record=next((r for r in candidates if r.get('fenceIndex')==i),candidates[0] if candidates else None)
                reason=runtime_reason(code,record)
                stdout,origin=expected_output(record) if record else (None,'no evidence')
                if stdout is None:reason=reason or 'No independent exact-output baseline; preserve as an explicitly unverified optional example'
                if reason:
                    optional.append({'fenceIndex':i,'codeSha256':digest(code.encode()),'reason':reason,'independentlyExecuted':False})
                    replacements.append((match.start(),match.start()+len('```'+match[1]),'Runtime boundary: '+reason+'. This example is not certified as independently executed in the portable core.\n\n```python optional-runtime'))
                else:
                    example={'id':f'author-{lid}-fence-{i}','lesson':lid,'code':code,'stdout':stdout,'dependencies':[],'expectedOrigin':origin,'fenceIndex':i}
                    if record.get('intentionalError') is True and record.get('expectedExitStatus',0)!=0:
                        error_lines=re.findall(r'^([A-Za-z][A-Za-z0-9_]*): (.+)$',record.get('actualStderr',''),re.M)
                        require(error_lines,'intentional error needs explicit type/message evidence')
                        error_type,message=error_lines[-1];example['expectedError']={'type':error_type,'message':message}
                    examples.append(example)
            for start,end,value in reversed(replacements):source=source[:start]+value+source[end:]
            current=fences(source);old_fences=fences(old)
            old_records=[r for r in legacy_examples+backend_examples if r['lesson']==lid]
            old_records={r['id']:r for r in old_records}
            append='\n## Retained executable regression lab\n\nThese small checked programs preserve the earlier curriculum\'s numerical invariants. Successful assertion-only checks may produce no stdout.\n'
            old_to_new={}
            for oi,(language,code) in enumerate(old_fences):
                if language!='python':continue
                record=next((r for r in old_records.values() if r['code']==code),None)
                if record is None and final_author:
                    record={'id':f'legacy-unregistered-{lid}-{oi}','lesson':lid,'code':code,'stdout':None}
                require(record is not None,f'missing legacy registry: {lid}/{oi}')
                reason=runtime_reason(code,record)
                if record.get('stdout') is None:reason=reason or 'Retained legacy demonstration has no registered exact-output expectation; independent execution is not claimed'
                reviewed_process_fixture=lid in {'development-git-and-github','development-operating-system-basics'}
                if reviewed_process_fixture:reason=None
                if reason:
                    ni=len(current);current.append(('python optional-runtime',code));old_to_new[oi]=ni
                    append+='\nRuntime boundary: '+reason+'. Retained as a labelled optional demonstration, not a portable core execution claim.\n\n```python optional-runtime\n'+code+'\n```\n'
                    optional.append({'fenceIndex':ni,'codeSha256':digest(code.encode()),'reason':reason,'independentlyExecuted':False,'legacyExampleId':record['id']})
                    continue
                existing=next((e for e in examples if e['code']==code),None)
                if existing:
                    existing['id']=record['id'];old_to_new[oi]=existing['fenceIndex'];continue
                ni=len(current);old_to_new[oi]=ni;current.append(('python',code))
                if reviewed_process_fixture:append+='\nNative CPU regression fixture: this checked program requires local Git or CPython subprocesses. It is tested in a disposable Linux guest, not claimed to run in browser Pyodide.\n'
                append+='\n```python\n'+code+'\n```\n'
                examples.append({**record,'fenceIndex':ni,'expectedOrigin':'retained canonical/backend regression fixture',**({'reviewedNativeSubprocess':True} if reviewed_process_fixture else {})})
            source+=append
            readonly=[]
            for match in list(re.finditer(r'^```([^\n]*)\n(.*?)^```[ \t]*$',source,re.M|re.S))[::-1]:
                language=match[1].strip()
                if language in {'powershell','pycon','toml'}:
                    readonly.append(language)
                    source=source[:match.start()]+source[match.start():].replace('```'+match[1],'```text original-language='+language,1)
            for i,match in enumerate(re.finditer(r'^```([^\n]*)\n(.*?)^```[ \t]*$',source,re.M|re.S)):
                language=match[1].strip()
                if language.startswith('python ') and language!='python optional-runtime':optional.append({'fenceIndex':i,'codeSha256':digest(match[2].rstrip('\n').encode()),'reason':'Author-labelled optional Python runtime: '+language,'independentlyExecuted':False})
            walks={b['fenceIndex'] for b in side['blocks'] if b['kind']=='codeWalkthrough'}
            for b in old_side['blocks']:
                if b['kind']=='codeWalkthrough' and b['fenceIndex'] in old_to_new:
                    index=old_to_new[b['fenceIndex']]
                    if index not in walks:
                        side['blocks'].append({**b,'id':'retained-'+b['id'],'fenceIndex':index});walks.add(index)
            # New backend regression fences have no previous sidecar. Give a
            # descriptive reference rather than pretending to be a runtime trace.
            for e in examples:
                if e['fenceIndex'] not in walks:
                    side['blocks'].append({'id':'regression-'+str(e['fenceIndex']),'kind':'codeWalkthrough','title':'Read the retained numerical check','fenceIndex':e['fenceIndex'],'steps':[{'lineStart':1,'lineEnd':len(e['code'].splitlines()),'explanation':'Trace the given inputs and calculations, then verify each assertion against the worked reasoning above. This is a regression fixture, not runtime state inspection.'}]});walks.add(e['fenceIndex'])
            require([c for _,c in fences(source)][:len(original)]==[c for _,c in original],'original author code/order changed')
            complete_walkthroughs(source,side)
            target=output/'content/curriculum'/lesson['path'];target.parent.mkdir(parents=True,exist_ok=True);target.write_text(source,encoding='utf-8',newline='\n')
            save(output/f'content/curriculum/interactions/{lid}.json',side)
            rows.append({'lessonId':lid,'author':author,'path':lesson['path'],'canonicalStatus':lesson['status'],'originalCanonicalSha256':digest(old_path.read_bytes()) if old_path.exists() else None,'incomingSha256':digest(blob),'candidateSha256':digest(source.encode()),'originalFenceCount':len(original),'finalFenceCount':len(fences(source)),'optionalExamples':optional,'examples':examples,'retainedReasoning':bool(retained),'readOnlyLanguageNormalizations':readonly,'decision':'candidate only; static, security, execution and acceptance gates pending','independentTeachingApproval':False})
    require(len(rows)==(63 if final_author else 222),'exact assigned coverage required')
    save(output/'candidates.json',{'schemaVersion':'1.0.0','baseline':'69fc6e4' if final_author else '8f30591','archives':archives,'lessons':rows,'applied':False,'chatgpt3Imported':False})
    print(json.dumps({'lessons':len(rows),'coreChecks':sum(len(r['examples']) for r in rows),'optionalChecks':sum(len(r['optionalExamples']) for r in rows)},indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--final-author',action='store_true');parser.add_argument('--inbox',type=Path,required=True);parser.add_argument('--output',type=Path,required=True);args=parser.parse_args();prepare(args.inbox,args.output,final_author=args.final_author)
