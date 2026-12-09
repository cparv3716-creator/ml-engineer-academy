"""Refresh only generated statement explanations, retaining all teaching/code/data.

The hand-authored backpropagation reference is intentionally excluded.
"""
import re
from lesson_upgrade_tools import ROOT,INDEX,read_json,fences,save_upgrade
from guided_code import walkthrough


def without_generated_walks(body):
    return re.sub(r'^### Guided code walkthroughs\n.*?(?=^### |\Z)','',body,flags=re.M|re.S).strip()


def refresh():
    reviewed=read_json(INDEX)['lessons']
    changed=0
    for record in reviewed:
        if record['id']=='deep-learning-backpropagation-and-chain-rule': continue
        path=ROOT/record['path']; source=path.read_text(encoding='utf-8')
        original_fences=fences(source)
        data=read_json(ROOT/'interactions'/f"{record['id']}.json")
        sections=dict(re.findall(r'^## ([^\n]+)\n(.*?)(?=^## |\Z)',source,re.M|re.S))
        for heading,body in sections.items():
            cleaned=without_generated_walks(body)
            code_fences=[(info,code) for info,code in fences(cleaned) if info.split(' ',1)[0]=='python']
            if code_fences:
                cleaned+='\n\n### Guided code walkthroughs\n\n'
                for number,(info,code) in enumerate(code_fences,1):
                    label='Optional framework example' if info!='python' else 'Core example'
                    cleaned+=f'**{label} {number}: read before executing.**\n\n'
                    cleaned+='\n'.join(f"- Line {step['lineStart']}: {step['explanation']}" for step in walkthrough(code))+'\n\n'
                cleaned+='Predict the checked values before running. Core assertions are silent on success; optional framework execution is not implied by this walkthrough.'
            sections[heading]=cleaned
        walks=[(f'Understand Python example {i+1}',code,walkthrough(code)) for i,(info,code) in enumerate(original_fences) if info.split(' ',1)[0]=='python']
        for block in data['blocks']:
            if block['kind']!='codeWalkthrough': continue
            info,code=original_fences[block['fenceIndex']]
            if info.split(' ',1)[0]=='python': continue
            walks.append((block['title'],code,block['steps']))
            sections['Professional library implementation']+='\n\n### Guided code walkthroughs\n\n**'+block['title']+'**\n\n'+'\n'.join(f"- Line {s['lineStart']}: {s['explanation']}" for s in block['steps'])
        blocks=[b for b in data['blocks'] if b['kind']!='codeWalkthrough']
        prospective='\n\n'.join('## '+h+'\n'+body for h,body in sections.items())
        assert fences(prospective)==original_fences,(record['id'],'refusing a refresh that changes code/data fences')
        original_sections=dict(re.findall(r'^## ([^\n]+)\n(.*?)(?=^## |\Z)',source,re.M|re.S))
        assert all(without_generated_walks(original_sections[h])==without_generated_walks(sections[h]) for h in original_sections),(record['id'],'refusing a refresh that changes authored teaching prose')
        save_upgrade(record['id'],sections,blocks,walks,stage=record['stage'],math_status=record['mathematicalWalkthrough'],stdouts=record['stdouts'])
        updated=path.read_text(encoding='utf-8')
        assert fences(updated)==original_fences,(record['id'],'walkthrough refresh changed executable/data fences')
        after=dict(re.findall(r'^## ([^\n]+)\n(.*?)(?=^## |\Z)',updated,re.M|re.S))
        before=dict(re.findall(r'^## ([^\n]+)\n(.*?)(?=^## |\Z)',source,re.M|re.S))
        assert all(without_generated_walks(before[h])==without_generated_walks(after[h]) for h in before),(record['id'],'walkthrough refresh changed authored teaching material')
        changed+=updated!=source
    print(f'Refreshed generated walkthroughs for {changed} lessons; code, diagrams, teaching prose and the hand-authored reference preserved.')


if __name__=='__main__': refresh()
