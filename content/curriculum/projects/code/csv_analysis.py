"""Validate the study fixture and summarize observed durations by cohort."""
import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path

DEFAULT_DATA = Path(__file__).resolve().parents[2]/'datasets'/'study_sessions.csv'


def load(path):
    rows, seen = [], set()
    with Path(path).open(encoding='utf-8', newline='') as handle:
        reader = csv.DictReader(handle)
        required = {'session_id','learner','cohort','date','minutes','score'}
        if reader.fieldnames is None or set(reader.fieldnames) != required or len(reader.fieldnames) != len(required):
            raise ValueError('unexpected CSV columns')
        for line, row in enumerate(reader, 2):
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f'line {line}: wrong field count')
            key = row['session_id'].strip()
            if not key or key in seen:
                raise ValueError(f'line {line}: empty or duplicate session_id')
            if not row['cohort'].strip():
                raise ValueError(f'line {line}: empty cohort')
            seen.add(key)
            value = None if row['minutes'].strip() == '' else float(row['minutes'])
            if value is not None and (not math.isfinite(value) or value < 0):
                raise ValueError(f'line {line}: minutes must be nonnegative and finite')
            rows.append({**row, 'session_id': key, 'minutes': value})
    if not rows:
        raise ValueError('empty dataset')
    return rows


def summarize(rows):
    groups = defaultdict(list)
    for row in rows:
        groups[row['cohort']].append(row['minutes'])
    report = {}
    for cohort, values in sorted(groups.items()):
        observed = [value for value in values if value is not None]
        report[cohort] = {'rows': len(values), 'observed': len(observed),
            'missing': len(values)-len(observed),
            'mean_minutes': sum(observed)/len(observed) if observed else None}
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path', nargs='?', type=Path, default=DEFAULT_DATA)
    args = parser.parse_args()
    try:
        report = summarize(load(args.path))
    except (OSError, UnicodeError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
