"""Qualify two observed nonportable benchmark captures without changing code.

Run only after the first isolated pass has completed. Preserve the failed receipt
before retrying. Timing values are observations, never exact-output fixtures.
"""
import argparse
import re
from pathlib import Path
from import_author_package import load,save,digest,require
from lesson_upgrade_tools import fences

BENCHMARKS={'data-tools-broadcasting-and-vectorization':13,'data-tools-performance-comparisons':5}

def reconcile(directory):
    plan=load(directory/'candidates.json')
    runs=load(directory/'execution-results.json')
    backup=directory/'execution-first-pass.json'
    if not backup.exists(): save(backup,runs)
    for row in plan['lessons']:
        lid=row['lessonId']
        if lid not in BENCHMARKS: continue
        index=BENCHMARKS[lid]
        path=directory/'content/curriculum'/row['path']
        source=path.read_text(encoding='utf-8');parsed=fences(source)
        example=next((e for e in row['examples'] if e['fenceIndex']==index),None)
        if example is None: continue
        require(parsed[index]==('python',example['code']),'benchmark source mismatch')
        require('perf_counter' in example['code'] or 'timeit' in example['code'],'not a timing benchmark')
        observed=next(r for r in runs['lessons'] if r['lessonId']==lid)
        result=next(e for e in observed['examples'] if e['id']==example['id'])
        require(result['error'] is None and ('same values: True' in result['stdout'] or 'equivalent: True' in result['stdout']),'review numerical equivalence before qualifying timing output')
        match=list(re.finditer(r'^```([^\n]*)\n(.*?)^```[ \t]*$',source,re.M|re.S))[index]
        reason='Timing output depends on hardware, process scheduling and warm-up; numerical equivalence passed but exact timings are not portable'
        source=source[:match.start()]+'Runtime boundary: '+reason+'. The author timing capture is illustrative; this optional benchmark has no certified exact timing output.\n\n```python optional-runtime'+source[match.start()+len('```'+match[1]):]
        require([c for _,c in fences(source)]==[c for _,c in parsed],'benchmark qualification changed code/order')
        path.write_text(source,encoding='utf-8',newline='\n')
        row['candidateSha256']=digest(source.encode())
        row['examples']=[e for e in row['examples'] if e['id']!=example['id']]
        row['optionalExamples'].append({'fenceIndex':index,'codeSha256':digest(example['code'].encode()),'reason':reason,'independentlyExecuted':False,'observedNumericalEquivalence':True,'portableExactOutputValidated':False})
    # IEEE signed zero is numerically equal, but not a portable textual result.
    # Normalize only the displayed rounded bias, leaving training untouched.
    row=next(r for r in plan['lessons'] if r['lessonId']=='deep-learning-backpropagation-and-chain-rule')
    example=next(e for e in row['examples'] if e['fenceIndex']==6)
    old_line='print("weights:", w.round(6), "bias:", round(float(b), 6))'
    if old_line in example['code']:
        new_lines='rounded_bias = round(float(b), 6)\ndisplay_bias = 0.0 if rounded_bias == 0.0 else rounded_bias\nprint("weights:", w.round(6), "bias:", display_bias)'
        new_code=example['code'].replace(old_line,new_lines)
        path=directory/'content/curriculum'/row['path'];source=path.read_text(encoding='utf-8')
        require(source.count(example['code'])==1,'ambiguous training fixture')
        source=source.replace(example['code'],new_code)
        source+='\nDisplay reproducibility: the mini-project prints a rounded bias. IEEE floating-point can retain a negative sign on a value rounded to zero. `rounded_bias` preserves six-decimal rounding; `display_bias` prints zero without that sign. Neither assignment changes the trained parameter `b` or its gradients.\n'
        path.write_text(source,encoding='utf-8',newline='\n')
        row['codeReconciliations']=[{'fenceIndex':6,'beforeCodeSha256':digest(example['code'].encode()),'afterCodeSha256':digest(new_code.encode()),'reason':'Normalize IEEE signed zero for display only; leave model parameters and training unchanged'}]
        example['code']=new_code;row['candidateSha256']=digest(source.encode())
        side_path=directory/f"content/curriculum/interactions/{row['lessonId']}.json";side=load(side_path)
        block=next(b for b in side['blocks'] if b.get('fenceIndex')==6)
        block['steps']=[
            {'lineStart':1,'lineEnd':9,'explanation':'Create the small training and held-out arrays, then initialize the two feature weights, scalar bias and learning rate. Training and test rows stay separate.'},
            {'lineStart':11,'lineEnd':20,'explanation':'Define the stable sigmoid probability, mean binary cross entropy and analytical batch gradients. The residual is prediction probability minus label; average over training rows.'},
            {'lineStart':21,'lineEnd':30,'explanation':'Perturb one weight or the bias in each direction. Central finite differences independently check the analytical gradient before training begins; allclose compares within a stated tolerance.'},
            {'lineStart':31,'lineEnd':39,'explanation':'Repeat forward evaluation and gradient updates, reporting selected steps. Both weight and bias updates use gradients from the same parameter state. Held-out labels are used only for reporting accuracy and loss.'},
            {'lineStart':40,'lineEnd':42,'explanation':'Round a display copy of the bias to six decimals, normalize signed zero for reproducible printing, and show the learned weights. The actual trained bias b is unchanged.'},
        ]
        save(side_path,side)
    save(directory/'candidates.json',plan)
    save(directory/'static-input.json',[{'key':r['lessonId'],'source':(directory/'content/curriculum'/r['path']).read_text(encoding='utf-8'),'sidecar':load(directory/f"content/curriculum/interactions/{r['lessonId']}.json")} for r in plan['lessons']])

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('directory',type=Path);reconcile(parser.parse_args().directory)
