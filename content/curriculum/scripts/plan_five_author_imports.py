"""Validate a complete five-package import-contract set into external dry-run stages.

No apply operation exists here. Raw author deliveries must first be independently
reviewed/curated into the documented package.json contract. All five coverage
checks pass before any stage is created; the canonical curriculum is never written.
"""
import argparse
import tempfile
from pathlib import Path
from import_author_package import ROOT, load, read_archive, unique_json, require, stage, save, digest


def coverage(packages, owners):
    require(len(packages)==5 and len(owners)==5,'require all five consolidated final packages')
    require(sum(map(len,owners.values()))==285,'ownership must cover all 285 lessons')
    claimed=[lid for values in owners.values() for lid in values]
    require(len(set(claimed))==285,'ownership overlap')
    author_ids=[]
    for package in packages:
        author=package['authorId'];author_ids.append(author)
        require(author in owners,'unconfigured author')
        ids=[r['id'] for r in package['lessons']]
        require(len(ids)==len(set(ids)) and set(ids)==set(owners[author]),f'incomplete or conflicting final ownership: {author}')
    require(set(author_ids)==set(owners) and len(set(author_ids))==5,'duplicate/missing final author')


def plan(paths,ownership,output):
    require(not output.resolve().is_relative_to(ROOT.resolve()),'dry-run report must be outside canonical curriculum')
    owners=load(ownership)['authors']
    checksums=[digest(p.read_bytes()) for p in paths]
    require(len(checksums)==len(set(checksums)),'duplicate ZIPs cannot stand in for separate authors')
    packages=[unique_json(read_archive(p)['package.json'].decode()) for p in paths]
    coverage(packages,owners)
    require(not output.exists(),'dry-run report already exists; preserve prior evidence')
    # A temporary external stage exercises the unchanged importer without
    # retaining or applying candidate content in the canonical tree.
    reports=[]
    with tempfile.TemporaryDirectory(prefix='academy-five-final-') as directory:
        for path,package in zip(paths,packages):
            report=stage(path,ownership,Path(directory)/package['authorId'])
            reports.append(report)
    result={'schemaVersion':'1.0.0','mode':'dry-run-only','coverage':285,'authors':5,'applied':False,'packages':reports,
            'nextGates':['static MDX/KaTeX receipt for each curated package','independent code security and teaching review','pinned isolated execution receipts','canonical baseline/publication coordination for 59 planned lessons','review all five replacement plans before coordinated application; no automatic apply']}
    save(output,result)
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('packages',nargs=5,type=Path);parser.add_argument('--ownership',required=True,type=Path);parser.add_argument('--output',required=True,type=Path);args=parser.parse_args()
    result=plan(args.packages,args.ownership,args.output);print('Complete five-author set validated as a dry run; no content applied.')
