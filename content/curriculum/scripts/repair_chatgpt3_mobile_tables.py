"""Repair only the three tables observed overflowing in production mobile checks."""
import argparse,json,re
from pathlib import Path
from import_author_package import load,save,digest,require
from lesson_upgrade_tools import fences
TARGETS={'mathematics-random-variables-and-probability-distributions':(2,'rows'),'ml-foundations-regression-classification-and-clustering':(0,'columns'),'ml-foundations-self-supervised-learning':(0,'rows')}


def repair(directory,evidence):
    plan=load(directory/'candidates.json');observed={r['lessonId']:r for r in load(evidence) if not r['passed']}
    require(set(observed)==set(TARGETS),'repair only independently observed table overflows')
    for row in plan['lessons']:
        lid=row['lessonId']
        if lid not in TARGETS:continue
        index,orientation=TARGETS[lid];path=directory/'content/curriculum'/row['path'];source=path.read_text(encoding='utf-8')
        require(digest(source.encode())==observed[lid]['sourceSha256'],'stale browser evidence')
        tables=list(re.finditer(r'^\|.+\n(?:\|.*\n)+',source,re.M));match=tables[index]
        lines=match.group().strip().splitlines();headers=[s.strip() for s in lines[0].strip('|').split('|')]
        values=[[s.strip() for s in line.strip('|').split('|')] for line in lines[2:]]
        require(all(len(v)==len(headers) for v in values),'ambiguous table cells; manual review required')
        sections=[]
        if orientation=='rows':
            for v in values:sections.append('**'+headers[0]+': '+v[0]+'**\n\n'+'\n'.join('- **'+label+':** '+value for label,value in zip(headers[1:],v[1:])))
        else:
            for j,label in enumerate(headers[1:],1):sections.append('**'+label+'**\n\n'+'\n'.join('- **'+v[0]+':** '+v[j] for v in values))
        replacement='The comparison is arranged vertically so each label and value stays readable on a small screen.\n\n'+'\n\n'.join(sections)+'\n'
        amended=source[:match.start()]+replacement+source[match.end():]
        require(fences(source)==fences(amended),'table repair changed code/fence identity')
        path.write_text(amended,encoding='utf-8',newline='\n');row['candidateSha256']=digest(amended.encode())
        row['contentReconciliations']=[{'reason':'Production mobile table overflow; preserve every header and cell in vertical reading order','tableIndex':index,'orientation':orientation,'originalHeaders':headers,'originalRows':values,'beforeTableSha256':digest(match.group().encode())}]
    save(directory/'candidates.json',plan)
    save(directory/'static-input.json',[{'key':r['lessonId'],'source':(directory/'content/curriculum'/r['path']).read_text(encoding='utf-8'),'sidecar':load(directory/f"content/curriculum/interactions/{r['lessonId']}.json")} for r in plan['lessons']])

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('directory',type=Path);parser.add_argument('evidence',type=Path);args=parser.parse_args();repair(args.directory,args.evidence)
