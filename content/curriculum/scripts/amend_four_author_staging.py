"""Reviewed prose/assessment amendments with exact code preservation and rollback."""
import argparse,base64,json,subprocess,sys
from pathlib import Path
from import_author_package import ROOT,load,digest,require
from author_import_transaction import write_atomic,save_journal,rollback
from stage_four_author_integration import json_bytes
from staged_content_guard import verify
from lesson_upgrade_tools import fences


def plan(directory):
    verify(ROOT)
    candidates=load(directory/'candidates.json');runs=load(directory/'execution-results.json');website=load(directory/'website-contract-results.json')
    accepted=load(ROOT/'references/four-author-acceptance.json');index=load(ROOT/'lesson-upgrades/index.json');changes={}
    lid='mlops-model-monitoring-data-drift-and-concept-drift'
    incoming=next(r for r in candidates['lessons'] if r['lessonId']==lid)
    row=next(r for r in accepted['lessons'] if r['lessonId']==lid)
    source=(directory/'content/curriculum'/row['path']).read_bytes();old=(ROOT/row['path']).read_bytes()
    require(digest(old)==row['candidateSha256'],'current approved source drift')
    require(fences(old.decode())==fences(source.decode()),'prose amendment changed executable code/fence order')
    receipt=next(r for r in runs['lessons'] if r['lessonId']==lid);front=next(r for r in website if r['lessonId']==lid)
    require(receipt['passed'] is True and receipt['sourceSha256']==digest(source)==incoming['candidateSha256'],'amendment execution gate')
    require(front['passed'] is True and front['sourceSha256']==digest(source) and front['sidecarSha256']==row['candidateSidecarSha256'],'amendment frontend contract gate')
    changes[row['path']]=source;changes[f'lesson-upgrades/content/{lid}.mdx']=source
    row['candidateSha256']=digest(source);row['contentReconciliations']=incoming['contentReconciliations']
    next(r for r in index['lessons'] if r['id']==lid)['sourceSha256']=digest(source)
    # Align the existing public exercise ID with its already implemented BCE
    # checks. Preserve the earlier MSE worked lab and all question identities.
    bank=load(ROOT/'quizzes/guide-exercises.json');question=next(q for q in bank if q['id']=='backprop-coding')
    question['prompt']='Implement gradients(x, w, b, y) for a sigmoid neuron with binary cross entropy. Return (dw, db) before updating parameters. Check both labels at zero logit and a nonzero logit.'
    question['answer']='def gradients(x, w, b, y):\n    import math\n    logit = w * x + b\n    if logit >= 0:\n        probability = 1 / (1 + math.exp(-logit))\n    else:\n        exp_logit = math.exp(logit)\n        probability = exp_logit / (1 + exp_logit)\n    residual = probability - y\n    return residual * x, residual'
    question['explanation']='For sigmoid and binary cross entropy, dL/dz=p-y. Multiply by x for the weight path and by 1 for the bias path. At x=2,w=b=0,y=1, p=0.5 and the gradients are (-1,-0.5); for y=0 they are (1,0.5). For x=-1,w=0.5,b=0.1,y=1, z=-0.4 and p is about 0.40131234, giving dw about 0.59868766 and db about -0.59868766. These are gradients, not updated parameters. The retained half-squared-error example uses a different loss.'
    changes['quizzes/guide-exercises.json']=json_bytes(bank)
    bank=load(ROOT/'quizzes/guide-topic.json');question=next(q for q in bank if q['id']=='backprop-quiz')
    question['prompt']='For the retained affine model and half-squared error L=0.5*(w*x+b-y)**2 at x=2,y=4,w=1,b=0, which pair is the analytical gradient? A: weight -2, bias -4; B: weight -4, bias -2.'
    changes['quizzes/guide-topic.json']=json_bytes(bank)
    next(r for r in accepted['lessons'] if r['lessonId']=='deep-learning-backpropagation-and-chain-rule')['assessmentReconciliations']=['Clarify the retained MSE MCQ loss explicitly; align backprop-coding instructions/solution with the existing sigmoid/BCE deterministic checker. IDs and objective associations unchanged.']
    changes['lesson-upgrades/index.json']=json_bytes(index)
    changes['references/four-author-acceptance.json']=json_bytes(accepted)
    changes['references/four-author-execution.json']=json_bytes(runs)
    changes['references/four-author-website-contract.json']=json_bytes(website)
    changes['references/four-author-static-validation.json']=json_bytes([{k:v for k,v in r.items() if k!='fences'} for r in load(directory/'static-results.json')])
    return changes


def apply(directory,journal):
    require(subprocess.check_output(['git','branch','--show-current'],cwd=ROOT.parents[1],text=True).strip()=='codex/four-author-staging','staging branch required')
    require(not journal.exists() and not journal.resolve().is_relative_to(ROOT.resolve()),'fresh external journal required')
    changes=plan(directory);records=[]
    for name,data in changes.items():
        before=(ROOT/name).read_bytes() if (ROOT/name).exists() else None
        records.append({'path':name,'before':base64.b64encode(before).decode() if before is not None else None,'beforeSha256':digest(before) if before is not None else None,'afterSha256':digest(data)})
    save_journal(journal,{'schemaVersion':'1.0.0','status':'prepared','changes':records})
    try:
        for name,data in changes.items():write_atomic(ROOT/name,data)
        subprocess.run([sys.executable,str(ROOT/'scripts/validate.py')],check=True,cwd=ROOT)
        subprocess.run(['node',str(ROOT/'scripts/check-mdx.mjs')],check=True,cwd=ROOT)
    except BaseException:
        rollback(journal);raise
    state=load(journal);state['status']='applied';save_journal(journal,state)
    print('Amended',len(changes),'files; rollback this journal before the original import journal.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('directory',type=Path);parser.add_argument('--apply',action='store_true');parser.add_argument('--journal',type=Path);args=parser.parse_args()
    if args.apply:
        require(args.journal is not None,'external journal required');apply(args.directory,args.journal)
    else:print(json.dumps({'mode':'dry-run','files':sorted(plan(args.directory))},indent=2))
