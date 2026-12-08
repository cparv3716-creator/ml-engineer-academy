"""Write an accessible SVG of observed cohort means; refuse to overwrite files."""
import argparse
from html import escape
from pathlib import Path
from csv_analysis import DEFAULT_DATA, load, summarize


def render(report):
    available = [(name, value) for name, value in sorted(report.items()) if value['mean_minutes'] is not None]
    if not available:
        raise ValueError('no observed means to plot')
    maximum = max(value['mean_minutes'] for _, value in available)
    width = max(640, 120+len(available)*170)
    elements = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 400" role="img" aria-labelledby="title description">',
        '<title id="title">Observed mean study minutes by cohort</title>',
        '<desc id="description">Synthetic teaching fixture. Bars start at zero. Labels include observed and total counts.</desc>',
        '<rect width="100%" height="100%" fill="white"/>',
        '<g font-family="sans-serif" fill="#172554">',
        '<text x="40" y="30" font-size="20">Observed mean minutes (synthetic fixture)</text>',
        '<path d="M60 65 V310 H600" stroke="#172554" fill="none"/>',
        '<text x="30" y="315">0</text>']
    for index, (name, value) in enumerate(available):
        height = 210*value['mean_minutes']/maximum if maximum else 0
        x = 110+index*170
        label = escape(str(name))
        elements.extend([f'<rect x="{x}" y="{310-height:.2f}" width="90" height="{height:.2f}" fill="#2563eb"/>',
            f'<text x="{x}" y="{295-height:.2f}">{value["mean_minutes"]:.1f} min</text>',
            f'<text x="{x}" y="340">Cohort {label}</text>',
            f'<text x="{x}" y="365">n={value["observed"]}/{value["rows"]}</text>'])
    return '\n'.join(elements+['</g></svg>'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--data', type=Path, default=DEFAULT_DATA)
    args = parser.parse_args()
    try:
        svg = render(summarize(load(args.data)))
        with args.output.open('x', encoding='utf-8') as handle:
            handle.write(svg)
    except (OSError, UnicodeError, ValueError) as error:
        parser.error(str(error))
    print(args.output)


if __name__ == '__main__':
    main()
