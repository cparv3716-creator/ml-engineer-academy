// Parse and compile trusted educational source, including strict KaTeX math.
// This script does not evaluate compiled code or integrate an application.
import {readFile, readdir} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import path from 'node:path';
import {compile} from '@mdx-js/mdx';
import remarkMath from 'remark-math';
import remarkFrontmatter from 'remark-frontmatter';
import rehypeKatex from 'rehype-katex';
import katex from 'katex';
import {normalizeDisplayMath} from './static-content.mjs';

const root = path.resolve(fileURLToPath(new URL('..', import.meta.url)));
const manifest = JSON.parse(await readFile(path.join(root, 'manifest.json'), 'utf8'));
const draftIndex = JSON.parse(await readFile(path.join(root, 'drafts/index.json'), 'utf8'));
function staticLessonOnly() {
  return function check(tree) {
    function visit(node) {
      if (node.type.startsWith('mdx')) {
        throw new Error(`Unexpected executable MDX node ${node.type}: ${node.value ?? node.name ?? ''}`);
      }
      if (node.type === 'math' || node.type === 'inlineMath') {
        katex.renderToString(node.value, {throwOnError:true,strict:'error',trust:false,displayMode:node.type==='math'});
      }
      for (const child of node.children ?? []) visit(child);
    }
    visit(tree);
  };
}
async function checkFile(relativePath) {
  const sourcePath = path.resolve(root, relativePath);
  if (!sourcePath.startsWith(root + path.sep)) throw new Error('Content path escapes root');
  const source = await readFile(sourcePath, 'utf8');
  try {
    await compile({value: normalizeDisplayMath(source), path: sourcePath}, {
      remarkPlugins: [remarkFrontmatter, remarkMath, staticLessonOnly],
      rehypePlugins: [[rehypeKatex, {strict: 'error', throwOnError: true}]],
    });
  } catch (error) {
    console.error(`Failed MDX compilation: ${relativePath}`);
    throw error;
  }
}
let count = 0;
for (const track of manifest.tracks) {
  for (const module of track.modules) {
    for (const lesson of module.lessons) {
      if (lesson.status === 'planned') continue;
      await checkFile(lesson.path);
      count++;
    }
  }
}
const nodes = new Map(manifest.tracks.flatMap(t => t.modules.flatMap(m => m.lessons)).map(l => [l.id,l]));
for (const draft of draftIndex.drafts) {
  if (draft.status !== 'draft' || nodes.get(draft.id)?.status !== 'planned' ||
      draft.path !== `drafts/lessons/${draft.id}.mdx`) throw new Error('Invalid editorial draft registration');
  await checkFile(draft.path);
}
console.log(`Compiled ${count} catalog lessons and ${draftIndex.drafts.length} editorial drafts with strict KaTeX and static MDX.`);
let interactionFiles=[];
try { interactionFiles=await readdir(path.join(root,'interactions')); }
catch(error) { if(error.code!=='ENOENT') throw error; }
let mathSteps=0;
for(const file of interactionFiles.filter(name=>name.endsWith('.json'))) {
  const sidecar=JSON.parse(await readFile(path.join(root,'interactions',file),'utf8'));
  for(const block of sidecar.blocks) {
    if(block.kind!=='derivation') continue;
    for(const step of block.steps) {
      katex.renderToString(step.latex,{throwOnError:true,strict:'error',displayMode:true,trust:false});
      mathSteps++;
    }
  }
}
console.log(`Validated ${mathSteps} interaction derivation steps with strict KaTeX.`);
