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
    save(directory/'candidates.json',plan)
    save(directory/'static-input.json',[{'key':r['lessonId'],'source':(directory/'content/curriculum'/r['path']).read_text(encoding='utf-8'),'sidecar':load(directory/f"content/curriculum/interactions/{r['lessonId']}.json")} for r in plan['lessons']])

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('directory',type=Path);reconcile(parser.parse_args().directory)
