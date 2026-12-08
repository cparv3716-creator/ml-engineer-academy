"""Summarize one UTF-8 text file without silently suppressing read errors."""
import argparse
import json
from collections import Counter
from pathlib import Path


def process(path):
    lines, words, characters = 0, Counter(), 0
    with Path(path).open(encoding='utf-8') as handle:
        for line in handle:
            lines += 1
            characters += len(line)
            words.update(line.casefold().split())
    top = sorted(words.items(), key=lambda pair: (-pair[1], pair[0]))[:5]
    return {'lines': lines, 'characters': characters, 'words': sum(words.values()),
            'unique_words': len(words), 'top_words': top}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path', type=Path)
    args = parser.parse_args()
    try:
        result = process(args.path)
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
