"""Read-only author audit and original-source packaging. Never imports or executes author code."""
import argparse
import ast
import hashlib
import json
import re
import subprocess
import tempfile
import zipfile
import stat
from collections import Counter
from pathlib import Path
from import_author_package import ROOT, read_archive, unique_json, save, digest, require, safe_name, MAX_MEMBER, MAX_TOTAL, MAX_FILES
from lesson_structure import frontmatter
from validate_interactions import check_sidecar, PRESETS
import validate_interactions

TRACKS = {'agent-01': ['development','python','software-engineering'],
          'agent-02': ['data-tools','eda','preprocessing'],
          'agent-03': ['mathematics','ml-foundations','dimensionality','supervised'],
          'agent-04': ['ensembles','unsupervised','evaluation','mlops','portfolio'],
          'agent-05': ['deep-learning','nlp-generative','specialized']}
COUNTS = {'agent-01':53,'agent-02':52,'agent-03':63,'agent-04':62,'agent-05':55}


def inspect_archive(path):
    """Keep oversized non-executable evidence quarantined, never extracted/opened.

    The importer's member limit remains unchanged. Audit streams hashes of large
    evidence assets within its total size budget and reads only bounded text files.
    """
    oversized=[];seen=set();total=0
    with tempfile.TemporaryDirectory(prefix='academy-zip-audit-') as directory:
        filtered=Path(directory)/'bounded.zip'
        with zipfile.ZipFile(path) as source, zipfile.ZipFile(filtered,'w') as target:
            require(len(source.infolist())<=MAX_FILES,'too many ZIP members')
            for item in source.infolist():
                name=safe_name(item.filename.rstrip('/') if item.is_dir() else item.filename)
                require(name.casefold() not in seen,'duplicate/case-colliding member');seen.add(name.casefold())
                require(stat.S_IFMT(item.external_attr>>16) in (0,stat.S_IFREG,stat.S_IFDIR),'special ZIP file')
                require(not item.flag_bits&1,'encrypted ZIP')
                total+=item.file_size;require(total<=MAX_TOTAL,'expanded archive limit')
                if item.file_size>MAX_MEMBER:
                    require(name.startswith('evidence/assets/'),'oversized source or metadata')
                    sha=hashlib.sha256();size=0
                    with source.open(item) as stream:
                        while block:=stream.read(65536):
                            size+=len(block);require(size<=item.file_size,'asset expansion mismatch');sha.update(block)
                    require(size==item.file_size,'asset size mismatch')
                    oversized.append({'path':name,'bytes':size,'sha256':sha.hexdigest(),'status':'quarantined; exceeds unchanged importer member limit; not extracted or rendered'})
                else:target.writestr(item,source.read(item))
        return read_archive(filtered,require_package=False),oversized


def git_bytes(commit, path):
    return subprocess.check_output(['git','show',f'{commit}:{path}'],cwd=ROOT.parents[1])


def revision(ref):
    return subprocess.check_output(['git','rev-parse',ref],cwd=ROOT.parents[1],text=True).strip()


def ownership(manifest):
    result={a:[l['id'] for t in manifest['tracks'] if t['id'] in tracks for m in t['modules'] for l in m['lessons']] for a,tracks in TRACKS.items()}
    require({a:len(v) for a,v in result.items()}==COUNTS,'assignment count drift')
    require(len({lid for ids in result.values() for lid in ids})==285,'ownership overlap/gap')
    return result


def execution_records(files,lid):
    selected=[]
    for name,data in files.items():
        if name==f'evidence/execution/{lid}.json' or name.startswith(f'evidence/execution/{lid}/') and name.endswith('.json') and not name.endswith('/index.json'):
            value=unique_json(data.decode('utf-8'))
            records=value if isinstance(value,list) else value.get('examples',[value])
            for record in records:
                if not isinstance(record,dict):continue
                r=dict(record)
                if 'exact_source' in r:
                    for original,normalized in [('exact_source','source'),('fence_index','fenceIndex'),('expected_stdout','expectedStdout'),('actual_stdout','actualStdout'),('actual_stderr','actualStderr'),('source_sha256','sourceSha256'),('exit_status','actualExitStatus')]:
                        if original in r:r[normalized]=r[original]
                if 'source' in r:selected.append((name,r))
    return selected


def audit_execution(files,lid,fences):
    rows=[];seen=[]
    for name,item in execution_records(files,lid):
        errors=[];index=item.get('fenceIndex');source=item['source']
        bound=type(index) is int and 0<=index<len(fences) and source.rstrip('\n')==fences[index]['code'].rstrip('\n')
        if not bound:errors.append('source/fence mismatch')
        recorded=item.get('sourceSha256',item.get('sourceSHA256'))
        if recorded and recorded!=digest(source.encode()):errors.append('source checksum mismatch')
        expected=item.get('expectedStdout')
        if isinstance(item.get('expected'),dict):expected=item['expected'].get('stdout',expected)
        actual=item.get('actualStdout',item.get('stdout'))
        if expected is not None and actual is not None and expected!=actual:errors.append('exact expected/actual stdout mismatch')
        expected_exit=item.get('expectedExitStatus',0)
        actual_exit=item.get('actualExitStatus',item.get('exitStatus'))
        if actual_exit is not None and actual_exit!=expected_exit:errors.append('exit status differs; intentional-error review required')
        if index in seen:errors.append('duplicate execution fence record')
        seen.append(index)
        rows.append({'path':name,'fenceIndex':index,'sourceBound':bound,'sourceChecksumPresent':bool(recorded),'actualOutputPresent':actual is not None,'expectedOutputPresent':expected is not None,'errors':errors,'authorStatus':item.get('verificationStatus',item.get('verification',item.get('status',item.get('verified')))),'trust':'author-supplied, not independently executed'})
    py={i for i,f in enumerate(fences) if f['language'].split()[0] in ('py','python')}
    syntax=[]
    for i in sorted(py):
        try:ast.parse(fences[i]['code'])
        except SyntaxError as error:syntax.append({'fenceIndex':i,'error':str(error),'interpretation':'requires intentional-error/author correction review; not executed'})
    return {'records':rows,'pythonFenceIndices':sorted(py),'syntaxErrors':syntax,'missingPythonFenceEvidence':sorted(py-set(i for i in seen if type(i) is int)),'independentlyExecuted':False}


def source_zip(inbox,main,backend,nodes,assigned):
    output=inbox/'agent-03/chatgpt3-63-source.zip';output.parent.mkdir(parents=True,exist_ok=True)
    backend_manifest=unique_json(git_bytes(backend,'content/curriculum/manifest.json').decode())
    backend_nodes={l['id']:l for t in backend_manifest['tracks'] for m in t['modules'] for l in m['lessons']}
    data={};records=[]
    for lid in assigned:
        lesson=nodes[lid];ref=main if lesson['status']=='published' else backend
        path='content/curriculum/'+lesson['path'];blob=git_bytes(ref,path)
        require(backend_nodes[lid]['path']==lesson['path'],'backend path drift')
        data[path]=blob
        records.append({'lessonId':lid,'path':path,'sourceCommit':ref,'sourceSha256':digest(blob),'mainStatus':lesson['status'],'sourceStatus':frontmatter(blob.decode())[0]['status']})
    require(Counter(r['sourceCommit'] for r in records)==Counter({main:37,backend:26}),'expected 37 main and 26 backend sources')
    for ref,label in [(main,'main'),(backend,'backend-684bb2c')]:
        for name in ['manifest.json','prerequisites.json']+[f'tracks/{t}.json' for t in TRACKS['agent-03']]:
            data[f'source-metadata/{label}/{name}']=git_bytes(ref,'content/curriculum/'+name)
    data['content/curriculum/manifest.json']=git_bytes(main,'content/curriculum/manifest.json')
    for name in ['quizzes/math-ml-examples.json','quizzes/math-ml-exercises.json','quizzes/math-ml-topic.json']:
        data['source-metadata/backend-684bb2c/'+name]=git_bytes(backend,'content/curriculum/'+name)
    data['source-index.json']=(json.dumps({'schemaVersion':'1.0.0','purpose':'Original source material only; not completed author deliveries or publication approval','mainCommit':main,'backendCommit':backend,'lessons':records},indent=2)+'\n').encode()
    data['README.md']=b'Original ChatGPT 3 source package: 63 lessons, 37 from frozen main and 26 from 684bb2c. Preserve IDs and paths. Source metadata is copied byte-for-byte; main planned statuses do not approve publication. Supporting backend banks include other lessons and are reference material, not additional owned deliveries. Do not execute source examples without review and isolation.\n'
    if output.exists():
        with zipfile.ZipFile(output) as old:
            require({n:old.read(n) for n in old.namelist()}==data,'existing ChatGPT 3 source ZIP differs; preserve and resolve manually')
    else:
        with zipfile.ZipFile(output,'x',compression=zipfile.ZIP_DEFLATED) as archive:
            for name,blob in sorted(data.items()):archive.writestr(name,blob)
    with zipfile.ZipFile(output) as archive:
        require(all(archive.read(name)==blob for name,blob in data.items()),'source ZIP readback failure')
    return {'path':str(output),'sha256':digest(output.read_bytes()),'lessons':records,'countsByCommit':dict(Counter(r['sourceCommit'] for r in records))}


def prepare(inbox,out):
    main,backend=revision('main'),revision('684bb2c')
    manifest=unique_json(git_bytes(main,'content/curriculum/manifest.json').decode())
    nodes={l['id']:l for t in manifest['tracks'] for m in t['modules'] for l in m['lessons']}
    assigned=ownership(manifest)
    # Pin the existing strict frontend contract as data, not author executable code.
    frontend=git_bytes('8d74ba5','src/lib/interactive-contract.ts').decode()
    custom=frontend.split('export const customExperimentIds = [',1)[1].split('] as const',1)[0]
    mapping=frontend.split('export const existingExperimentMap = {',1)[1].split('} as const',1)[0]
    confirmed=set(re.findall(r'"([a-z0-9-]+)"',custom))
    confirmed.update(quoted or bare for quoted,bare in re.findall(r'^\s*(?:"([a-z0-9-]+)"|([a-z][a-z0-9]*)):',mapping,re.M))
    confirmed.discard('')
    require(PRESETS==confirmed,'curriculum registry differs from pinned confirmed frontend registry')
    bundles=[];archives=[];hashes={};static=[]
    for agent in ['agent-01','agent-02','agent-04','agent-05']:
        for archive in sorted((inbox/agent).glob('*.zip')):
            checksum=digest(archive.read_bytes());duplicate=hashes.get(checksum)
            archives.append({'path':str(archive),'sha256':checksum,'duplicateOf':duplicate,'originalPreserved':True})
            if duplicate:continue
            hashes[checksum]=str(archive)
            files,oversized=inspect_archive(archive)
            json_errors=[]
            for name,data in files.items():
                if name.endswith('.json'):
                    try:unique_json(data.decode('utf-8'))
                    except (ValueError,UnicodeError) as e:json_errors.append({'path':name,'error':str(e)})
            lessons=[]
            for name,blob in files.items():
                if not name.endswith('.mdx'):continue
                source=blob.decode('utf-8');meta,_=frontmatter(source);lid=meta['id']
                require(lid in assigned[agent],f'unowned lesson {agent}/{lid}')
                require(name=='content/curriculum/'+nodes[lid]['path'],f'noncanonical delivered path {name}')
                sidepath=f'content/curriculum/interactions/{lid}.json';side=unique_json(files[sidepath].decode()) if sidepath in files else None
                key=agent+'/'+lid;static.append({'key':key,'source':source,'sidecar':side})
                lessons.append({'lessonId':lid,'path':name,'sourceSha256':digest(blob),'canonicalSha256':digest((ROOT/nodes[lid]['path']).read_bytes()) if (ROOT/nodes[lid]['path']).is_file() else None,'source':source,'sidecar':side,'sidecarSha256':digest(files[sidepath]) if side else None})
            require(len({r['lessonId'] for r in lessons})==len(lessons),'duplicate lesson delivery within bundle')
            bundles.append({'agent':agent,'path':str(archive),'sha256':checksum,'files':files,'lessons':lessons,'jsonErrors':json_errors,'oversizedAssets':oversized})
    out.mkdir(parents=True,exist_ok=True)
    # Only static source passes to Node. Author Python and supporting scripts never run.
    with tempfile.TemporaryDirectory(prefix='academy-author-static-') as directory:
        inp,output=Path(directory)/'input.json',Path(directory)/'output.json';save(inp,static)
        subprocess.run(['node',str(ROOT/'scripts/audit-author-static.mjs'),str(inp),str(output)],cwd=ROOT,check=True)
        compiled={r['key']:r for r in unique_json(output.read_text())}
    inventory=[];bundle_reports=[]
    for bundle in bundles:
        for row in bundle['lessons']:
            lid=row['lessonId'];result=compiled[bundle['agent']+'/'+lid];source=row.pop('source');side=row.pop('sidecar');errors=[]
            # Reuse exact v1 field/range checks with the confirmed frontend preset registry
            # only in this audit context. The canonical importer's allowlist is untouched.
            previous=validate_interactions.PRESETS
            try:
                validate_interactions.PRESETS=confirmed
                require(side is not None,'missing sidecar')
                check_sidecar(side,nodes[lid],source)
                require(len(bundle['files'][f'content/curriculum/interactions/{lid}.json'])<=128*1024,'frontend sidecar size limit')
                require(len(side['blocks'])<=40,'frontend interaction block limit')
                used=set()
                for block in side['blocks']:
                    require(len(block['id'])<=100 and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',block['id']),'frontend interaction ID format')
                    if 'title' in block:require(len(block['title'])<=200,'frontend title length')
                    def text_limits(value):
                        if isinstance(value,str):require(len(value)<=4000,'frontend interaction text limit')
                        elif isinstance(value,dict):
                            for nested in value.values():text_limits(nested)
                        elif isinstance(value,list):
                            for nested in value:text_limits(nested)
                    text_limits(block)
                    if block['kind']=='knowledgeCheck':require(len(block['options'])<=8 and all(len(v)<=1000 for v in block['options']),'frontend knowledge options limit')
                    if block['kind'] in ('derivation','codeWalkthrough'):require(len(block['steps'])<=40,'frontend step limit')
                    if block['kind']=='codeWalkthrough':
                        idx=block['fenceIndex'];require(idx not in used,'multiple walkthroughs on one fence');used.add(idx)
                        require(idx<len(result['fences']),'AST fence index mismatch')
                        require(all(s['lineEnd']<=len(result['fences'][idx]['code'].splitlines()) for s in block['steps']),'AST line range mismatch')
            except (ValueError,AssertionError) as e:errors.append(str(e))
            finally:validate_interactions.PRESETS=previous
            presets=[b['preset'] for b in (side or {}).get('blocks',[]) if b['kind']=='experiment']
            execution=audit_execution(bundle['files'],lid,result['fences'])
            # Keep inventory as metadata, not a second copy of 189 authors' code.
            result['fences']=[{'language':f['language'],'sourceSha256':digest(f['code'].encode()),'lineCount':len(f['code'].splitlines())} for f in result['fences']]
            math=[{'path':n,'sha256':digest(blob),'trust':'author-supplied; independent mathematical review pending'} for n,blob in bundle['files'].items() if n.startswith(f'evidence/mathematical-verification/{lid}.')]
            row.update(agent=bundle['agent'],archiveSha256=bundle['sha256'],changedFromCanonical=row['sourceSha256']!=row['canonicalSha256'],static=result,sidecarErrors=errors,presets=presets,unregisteredPresets=sorted(set(presets)-PRESETS),previousRegistryUnsupportedPresets=sorted(set(presets)-{'single-neuron','linear-regression','gradient-descent'}),execution=execution,mathematicalEvidence=math,independentTeachingApproval=False,imported=False)
            inventory.append(row)
        bundle_reports.append({'agent':bundle['agent'],'path':bundle['path'],'sha256':bundle['sha256'],'actualLessonCount':len(bundle['lessons']),'jsonErrors':bundle['jsonErrors'],'directImporterContractReady':'package.json' in bundle['files'],'files':len(bundle['files']),'oversizedAssets':bundle['oversizedAssets']})
    ids=[r['lessonId'] for r in inventory];require(len(ids)==len(set(ids)),'cross-package ownership conflict')
    sources=source_zip(inbox,main,backend,nodes,assigned['agent-03'])
    backend_paths=list((inbox/'agent-04/backend-source').glob('*.zip'));require(len(backend_paths)==1,'expected preserved backend source ZIP')
    source_path=backend_paths[0];source_files=read_archive(source_path,require_package=False)
    expected=[lid for lid in assigned['agent-04'] if lid.split('-',1)[0] in ('ensembles','unsupervised','evaluation')]
    source_lessons=[(n,b) for n,b in source_files.items() if n.endswith('.mdx')]
    require(len(source_lessons)==33,'backend source must contain exactly 33 MDX files')
    actual={frontmatter(b.decode())[0]['id']:n for n,b in source_lessons}
    require(set(actual)==set(expected) and len(actual)==33,'backend source ownership/count mismatch')
    require(all(name=='content/curriculum/'+nodes[lid]['path'] for lid,name in actual.items()),'backend source path mismatch')
    source_checks=[{'lessonId':lid,'path':name,'sourceSha256':digest(source_files[name]),'matchesBackendCommit':source_files[name]==git_bytes(backend,'content/curriculum/'+nodes[lid]['path'])} for lid,name in actual.items()]
    missing={a:sorted(set(lids)-{r['lessonId'] for r in inventory if r['agent']==a}) for a,lids in assigned.items()}
    report={'schemaVersion':'1.0.0','mode':'preparation-only-no-import-no-author-execution','mainCommit':main,'backendCommit':backend,'frontendContractCommit':revision('8d74ba5'),'confirmedPresets':sorted(confirmed),'archives':archives,'bundles':bundle_reports,'receivedUniqueLessons':len(inventory),'missing':missing,'chatgpt3Source':sources,'chatgpt4BackendSource':{'path':str(source_path),'sha256':digest(source_path.read_bytes()),'counts':dict(Counter(lid.split('-',1)[0] for lid in actual)),'lessons':source_checks,'countedAsDeliveries':False},'lessons':inventory}
    save(out/'inventory.json',report)
    save(out/'ownership.json',{'schemaVersion':'1.0.0','authors':assigned})
    print(json.dumps({'received':len(inventory),'counts':dict(Counter(r['agent'] for r in inventory)),'missing':{a:len(v) for a,v in missing.items()},'staticPassed':sum(not r['static']['errors'] for r in inventory),'sidecarPassed':sum(not r['sidecarErrors'] for r in inventory),'executionEvidenceIssues':sum(bool(e['errors']) for r in inventory for e in r['execution']['records']),'backend33AllMatch':all(r['matchesBackendCommit'] for r in source_checks)},indent=2))
    return report


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--inbox',type=Path,required=True);parser.add_argument('--output',type=Path,default=ROOT/'imports/five-author-preparation');args=parser.parse_args();prepare(args.inbox,args.output)
