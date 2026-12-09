// Match the engine's display-math normalization without changing authored files.
// Fenced examples remain byte-for-byte intact, including four-backtick/tilde fences.
export function normalizeDisplayMath(source) {
  let marker = '', minimum = 0;
  return source.split('\n').map(line => {
    const fence = /^\s*(`{3,}|~{3,})/.exec(line);
    if (fence) {
      const current = fence[1][0];
      if (!marker) { marker = current; minimum = fence[1].length; }
      else if (current === marker && fence[1].length >= minimum) marker = '';
      return line;
    }
    if (marker) return line;
    // Authors also use $$formula\ncontinued$$. Put delimiters on their own
    // lines before parsing; every resulting math node is still checked by KaTeX.
    // Callback replacements keep literal $$; replacement strings interpret it as $.
    return line.replace(/^\s*\$\$(?=\S)/, () => '$$\n').replace(/(?<=\S)\$\$\s*$/, () => '\n$$');
  }).join('\n');
}
