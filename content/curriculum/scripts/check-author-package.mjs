// Static compilation only. Never evaluate compiled MDX or author Python.
import {readFile, writeFile} from 'node:fs/promises';
import path from 'node:path';
import {compile} from '@mdx-js/mdx';
import remarkMath from 'remark-math';
import remarkFrontmatter from 'remark-frontmatter';
import rehypeKatex from 'rehype-katex';
import katex from 'katex';
import {createHash} from 'node:crypto';
import {normalizeDisplayMath} from './static-content.mjs';
const stage = path.resolve(process.argv[2] || '');
if (!process.argv[2]) throw Error('Usage: node scripts/check-author-package.mjs ABSOLUTE_STAGE');
const report = JSON.parse(await readFile(path.join(stage, 'report.json'), 'utf8'));
const bundle = JSON.parse(await readFile(path.join(stage, 'incoming/package.json'), 'utf8'));
for (const [name, expected] of Object.entries(report.incomingFileSha256)) {
  const target = path.resolve(stage, 'incoming', name);
  if (!target.startsWith(path.join(stage, 'incoming') + path.sep)) throw Error('Path escapes stage');
  if (createHash('sha256').update(await readFile(target)).digest('hex') !== expected) throw Error('Staged bytes changed; restage');
}
function staticOnly() {
  return tree => {
    function visit(node) {
      if (node.type.startsWith('mdx')) throw Error('Executable MDX is forbidden');
      if (node.type === 'math' || node.type === 'inlineMath') {
        katex.renderToString(node.value, {throwOnError: true, strict: 'error', trust: false});
      }
      if (node.type === 'link' || node.type === 'image') {
        if (/^(?:javascript|data|vbscript):/i.test(node.url)) throw Error('Unsafe content URL');
      }
      for (const child of node.children || []) visit(child);
    }
    visit(tree);
  };
}
const records = [];
for (const lesson of bundle.lessons) {
  const target = path.resolve(stage, 'incoming', lesson.path);
  if (!target.startsWith(path.join(stage, 'incoming') + path.sep)) throw Error('Path escapes stage');
  const source = await readFile(target);
  const sha256 = createHash('sha256').update(source).digest('hex');
  if (sha256 !== lesson.sha256) throw Error('Candidate changed; restage edited packages');
  await compile({value: normalizeDisplayMath(source.toString('utf8')), path: target}, {
    remarkPlugins: [remarkFrontmatter, remarkMath, staticOnly],
    rehypePlugins: [[rehypeKatex, {throwOnError: true, strict: 'error', trust: false}]],
  });
  if (lesson.sidecar) {
    const data = JSON.parse(await readFile(path.join(stage, 'incoming', lesson.sidecar), 'utf8'));
    for (const block of data.blocks) if (block.kind === 'derivation') {
      for (const step of block.steps) katex.renderToString(step.latex, {throwOnError: true, strict: 'error', trust: false});
    }
  }
  records.push({lessonId: lesson.id, sourceSha256: sha256});
}
await writeFile(path.join(stage, 'static-validation.json'), JSON.stringify({schemaVersion: '1.0.0', archiveSha256: report.archiveSha256, files: report.incomingFileSha256, status: 'passed', lessons: records}, null, 2) + '\n');
console.log(`Statically compiled ${records.length} candidates and their sidecar mathematics. No author code executed.`);
