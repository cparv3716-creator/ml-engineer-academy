"""Two explicitly reviewed author-03 repairs; never derive expected values from a run."""
import argparse,json,re
from pathlib import Path
from import_author_package import load,save,digest,require
from lesson_upgrade_tools import fences
from prepare_five_authors import inspect_archive,execution_records
from curate_four_authors import expected_output


def reconcile(directory):
    plan=load(directory/'candidates.json')
    require(len(plan['lessons'])==63,'exact author-03 set required')
    row=next(r for r in plan['lessons'] if r['lessonId']=='supervised-mae-mse-and-rmse')
    source_path=directory/'content/curriculum'/row['path'];source=source_path.read_text(encoding='utf-8')
    before=r'\\[-1,1]';after=r'\\\left[-1,1\right]'
    source=source.replace(before,after);source_path.write_text(source,encoding='utf-8',newline='\n')
    row['candidateSha256']=digest(source.encode())
    row['mathematicalReconciliations']=['Disambiguate a cases-row interval from optional LaTeX row spacing using left/right delimiters; the MAE subgradient interval is unchanged.']
    side_path=directory/f"content/curriculum/interactions/{row['lessonId']}.json";side=load(side_path)
    for block in side['blocks']:
        if block['kind']=='derivation':
            for step in block['steps']:step['latex']=step['latex'].replace(before,after)
    side_path.write_text(json.dumps(side,indent=2,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
    row=next(r for r in plan['lessons'] if r['lessonId']=='dimensionality-curse-of-dimensionality')
    source_path=directory/'content/curriculum'/row['path'];source=source_path.read_text(encoding='utf-8');parsed=fences(source)
    optional=next((r for r in row['optionalExamples'] if r['fenceIndex']==1),None)
    if optional:
        old=parsed[1][1]
        require("__import__('math').expm1" in old,'reviewed literal math import only')
        new=old.replace('from math import ceil, log, log1p','from math import ceil, log, log1p, expm1').replace("__import__('math').expm1",'expm1')
        require('__import__' not in new,'dynamic import still present')
        files,_=inspect_archive(Path(plan['archives'][0]['path']))
        record=next(r for _,r in execution_records(files,row['lessonId']) if r['source'].rstrip('\n')==old)
        stdout,origin=expected_output(record);require(isinstance(stdout,str),'preserved expected output required')
        matches=list(re.finditer(r'^```([^\n]*)\n(.*?)^```[ \t]*$',source,re.M|re.S));match=matches[1]
        source=source[:match.start()]+'```python\n'+new+'\n```'+source[match.end():]
        notice='Runtime boundary: Optional native process or dynamic-code demonstration; security review required before execution. This example is not certified as independently executed in the portable core.'
        source=source.replace(notice,'Execution review: use an explicit standard-library expm1 import. It evaluates exp(t)-1 accurately near zero; the probability formula and pre-existing numerical expectation are unchanged.',1)
        source_path.write_text(source,encoding='utf-8',newline='\n');row['candidateSha256']=digest(source.encode())
        row['optionalExamples']=[r for r in row['optionalExamples'] if r['fenceIndex']!=1]
        row['examples'].append({'id':'author-'+row['lessonId']+'-fence-1','lesson':row['lessonId'],'code':new,'stdout':stdout,'dependencies':[],'expectedOrigin':origin,'fenceIndex':1})
        row['examples'].sort(key=lambda r:r['fenceIndex'])
        row['codeReconciliations']=[{'fenceIndex':1,'beforeCodeSha256':digest(old.encode()),'afterCodeSha256':digest(new.encode()),'reason':'Replace literal dynamic math import with explicit expm1 import; unchanged calculation and pre-existing expected output.'}]
    save(directory/'candidates.json',plan)
    save(directory/'static-input.json',[{'key':r['lessonId'],'source':(directory/'content/curriculum'/r['path']).read_text(encoding='utf-8'),'sidecar':load(directory/f"content/curriculum/interactions/{r['lessonId']}.json")} for r in plan['lessons']])

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('directory',type=Path);reconcile(parser.parse_args().directory)
