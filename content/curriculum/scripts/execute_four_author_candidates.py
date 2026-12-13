"""Run statically screened candidate checks in disposable, resource-limited Docker.

No host execution fallback, host mounts, network or Docker socket inside guests.
One guest per lesson; fresh interpreter per example; no shared Python globals or import state.
Outputs are compared with pre-existing expected evidence, never generated as passes.
"""
import argparse
import ast
import json
import subprocess
import tempfile
import uuid
from pathlib import Path
from import_author_package import ROOT,load,save,digest,require
from lesson_upgrade_tools import fences
from prepare_five_authors import git_bytes

HARNESS=r'''
import json,sys,time,subprocess,pathlib,re,os,signal
payload=json.load(sys.stdin);items=payload['examples'];rows=[]
for relative,contents in payload['fixtures'].items():
 target=pathlib.Path('/tmp')/relative
 target.parent.mkdir(parents=True,exist_ok=True);target.write_text(contents,encoding='utf-8')
for item in items:
 target=pathlib.Path('/tmp')/('example-'+item['id']+'.py')
 target.write_text(item['code'],encoding='utf-8')
 start=time.monotonic();error=None;stdout='';stderr=''
 child=subprocess.Popen([sys.executable,'-I',str(target)],cwd='/tmp',stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,encoding='utf-8',start_new_session=True)
 try:
  stdout,stderr=child.communicate(timeout=30)
  if len(stdout)+len(stderr)>1000000:error={'type':'OutputLimit','message':'one MiB per-example output limit'};stdout=stdout[:1000000];stderr=stderr[:1000000]
  elif child.returncode:
   matches=re.findall(r'^([A-Za-z][A-Za-z0-9_]*): (.+)$',stderr,re.M)
   error={'type':matches[-1][0],'message':matches[-1][1]} if matches else {'type':'ProcessExit','message':str(child.returncode)}
 except subprocess.TimeoutExpired:
  os.killpg(child.pid,signal.SIGKILL);stdout,stderr=child.communicate();error={'type':'TimeoutError','message':'30-second example deadline'}
 rows.append({'id':item['id'],'stdout':stdout,'stderr':stderr,'error':error,'seconds':time.monotonic()-start})
print(json.dumps(rows))
'''


def screen(code):
    tree=ast.parse(code)
    blocked=[]
    for node in ast.walk(tree):
        if isinstance(node,ast.Call):
            name=node.func.id if isinstance(node.func,ast.Name) else node.func.attr if isinstance(node.func,ast.Attribute) else ''
            if name in {'eval','exec','compile','__import__','system','popen','fork','spawnl','spawnv'}:blocked.append(name)
        if isinstance(node,ast.ImportFrom) and node.module in {'ctypes','socket','subprocess'}:blocked.append(node.module)
        if isinstance(node,ast.Import):blocked.extend(n.name for n in node.names if n.name.split('.')[0] in {'ctypes','socket','subprocess'})
    return sorted(set(blocked))


def run(directory,image,selected=None):
    plan=load(directory/'candidates.json');static=load(directory/'static-results.json')
    require(all(not r['errors'] for r in static),'static MDX/KaTeX gate must pass all candidates')
    image_id=subprocess.check_output(['docker','image','inspect',image,'--format','{{.Id}}'],text=True).strip()
    require(image_id.startswith('sha256:'),'pinned local image ID required')
    output=directory/'execution-results.json'
    old=load(output) if output.exists() else {'lessons':[]}
    receipts={r['lessonId']:r for r in old['lessons']}
    rows=[r for r in plan['lessons'] if selected is None or r['lessonId'] in selected]
    fixture='datasets/study_sessions.csv'
    fixture_bytes=(ROOT/fixture).read_bytes()
    require(fixture_bytes==git_bytes('8f30591','content/curriculum/'+fixture),'unreviewed dataset fixture change')
    for number,lesson in enumerate(rows,1):
        path=directory/'content/curriculum'/lesson['path']
        require(digest(path.read_bytes())==lesson['candidateSha256'],'candidate source changed')
        source_fences=fences(path.read_text(encoding='utf-8'))
        for example in lesson['examples']:
            require(source_fences[example['fenceIndex']][1]==example['code'],'registry code drift from candidate')
        approved_process=set()
        if lesson['lessonId'] in {'development-git-and-github','development-operating-system-basics'}:
            frozen=git_bytes('8f30591','content/curriculum/'+lesson['path']).decode()
            approved_process={code for language,code in fences(frozen) if language=='python'}
        signature=digest(json.dumps(lesson['examples'],sort_keys=True).encode())
        prior=receipts.get(lesson['lessonId'])
        if prior and prior.get('passed') is True and prior.get('sourceSha256')==lesson['candidateSha256'] and prior.get('registrySha256')==signature and prior.get('image')==image_id:
            print(f"CACHED {number}/{len(rows)} {lesson['lessonId']}",flush=True);continue
        blocked={e['id']:screen(e['code']) for e in lesson['examples'] if screen(e['code']) and not (e.get('reviewedNativeSubprocess') is True and e['code'] in approved_process)}
        if blocked:
            receipts[lesson['lessonId']]={'lessonId':lesson['lessonId'],'sourceSha256':lesson['candidateSha256'],'registrySha256':signature,'image':image_id,'securityBlocked':blocked,'examples':[],'passed':False}
            print('SECURITY REVIEW REQUIRED '+lesson['lessonId'],flush=True)
        else:
            name='academy-candidate-'+uuid.uuid4().hex
            command=['docker','run','--name',name,'--rm','--pull=never','--network=none','--read-only','--cap-drop=ALL','--security-opt=no-new-privileges','--pids-limit=64','--memory=768m','--cpus=1','--user=65534:65534','--tmpfs=/tmp:rw,noexec,nosuid,size=128m','--workdir=/tmp','--log-driver=none']
            for env in ['OPENBLAS_NUM_THREADS=1','OMP_NUM_THREADS=1','MKL_NUM_THREADS=1','NUMEXPR_NUM_THREADS=1','MPLBACKEND=Agg','MPLCONFIGDIR=/tmp/mpl','PYTHONHASHSEED=0']:
                command+=['--env',env]
            command+=['-i',image_id,'python','-I','-c',HARNESS]
            result=[];failure=None
            try:
                with tempfile.TemporaryFile() as out,tempfile.TemporaryFile() as err:
                    payload={'examples':lesson['examples'],'fixtures':{fixture:fixture_bytes.decode('utf-8')}}
                    process=subprocess.run(command,input=json.dumps(payload).encode(),stdout=out,stderr=err,timeout=300)
                    require(out.tell()<=16*1024*1024 and err.tell()<=1024*1024,'container output limit')
                    if process.returncode:
                        err.seek(0);failure=err.read().decode(errors='replace')[-1500:]
                    else:
                        out.seek(0);result=json.load(out)
            except subprocess.TimeoutExpired:failure='container lesson deadline exceeded'
            finally:
                subprocess.run(['docker','rm','--force',name],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=15)
            expected={e['id']:e for e in lesson['examples']}
            for item in result:
                example=expected[item['id']]
                item.update(codeSha256=digest(example['code'].encode()),expectedStdout=example['stdout'],expectedError=example.get('expectedError'),passed=item['error']==example.get('expectedError') and item['stdout']==example['stdout'])
            passed=not failure and len(result)==len(expected) and all(r['passed'] for r in result)
            receipts[lesson['lessonId']]={'lessonId':lesson['lessonId'],'sourceSha256':lesson['candidateSha256'],'registrySha256':signature,'image':image_id,'securityScreen':'AST review rejects process launch/dynamic eval; code executes only inside isolated guest','containerFailure':failure,'examples':result,'passed':passed}
            print(f"{'PASS' if passed else 'REVIEW'} {number}/{len(rows)} {lesson['lessonId']} ({sum(r['passed'] for r in result)}/{len(expected)})",flush=True)
        save(output,{'schemaVersion':'1.0.0','image':image_id,'scope':'reviewed portable/core fixtures only; optional native/GPU/service examples remain unexecuted','lessons':list(receipts.values())})
    print(json.dumps({'lessonsChecked':len(receipts),'passed':sum(r.get('passed') is True for r in receipts.values()),'examplesChecked':sum(len(r['examples']) for r in receipts.values())}),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('directory',type=Path);parser.add_argument('--image',required=True);parser.add_argument('--lesson',action='append');args=parser.parse_args();run(args.directory,args.image,set(args.lesson) if args.lesson else None)
