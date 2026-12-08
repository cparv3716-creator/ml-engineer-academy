// Parse and compile trusted educational source, including strict KaTeX math.
// This script does not evaluate compiled code or integrate an application.
import {readFile} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import path from 'node:path';
import {compile} from '@mdx-js/mdx';
import remarkMath from 'remark-math';
import remarkFrontmatter from 'remark-frontmatter';
import rehypeKatex from 'rehype-katex';

const root = fileURLToPath(new URL('..', import.meta.url));
const manifest = JSON.parse(await readFile(path.join(root, 'manifest.json'), 'utf8'));
function staticLessonOnly() {
  return function check(tree) {
    function visit(node) {
      if (node.type.startsWith('mdx')) {
        throw new Error(`Unexpected executable MDX node ${node.type}: ${node.value ?? node.name ?? ''}`);
      }
      for (const child of node.children ?? []) visit(child);
    }
    visit(tree);
  };
}
let count = 0;
for (const track of manifest.tracks) {
  for (const module of track.modules) {
    for (const lesson of module.lessons) {
      if (lesson.status === 'planned') continue;
      const sourcePath = path.join(root, lesson.path);
      const source = await readFile(sourcePath, 'utf8');
      try {
        await compile({value: source, path: sourcePath}, {
          remarkPlugins: [remarkFrontmatter, remarkMath, staticLessonOnly],
          rehypePlugins: [[rehypeKatex, {strict: 'error', throwOnError: true}]],
        });
      } catch (error) {
        console.error(`Failed MDX compilation: ${lesson.path}`);
        throw error;
      }
      count++;
    }
  }
}
console.log(`Compiled ${count} authored MDX lessons with strict KaTeX.`);
