// Static inspection of ZIP bytes supplied by the trusted preparation orchestrator.
// No author script, Python cell or compiled MDX is evaluated.
import {readFileSync,writeFileSync} from 'node:fs';
import {compile} from '@mdx-js/mdx';
import remarkMath from 'remark-math';
import remarkFrontmatter from 'remark-frontmatter';
import katex from 'katex';
import {normalizeDisplayMath} from './static-content.mjs';
import {unified} from 'unified';
import remarkParse from 'remark-parse';
const items=JSON.parse(readFileSync(process.argv[2],'utf8'));
const results=[];
for(const item of items){
 const row={key:item.key,fences:[],errors:[],mathExpressions:0,sidecarMathSteps:0};
 function inspect(){return tree=>{
  function visit(n){
   if(n.type==='code')row.fences.push({language:n.lang||'text',code:n.value});
   if(n.type.startsWith('mdx'))row.errors.push('Executable MDX node: '+n.type);
   if(n.type==='math'||n.type==='inlineMath'){
    row.mathExpressions++;
    try{katex.renderToString(n.value,{throwOnError:true,strict:'error',trust:false,displayMode:n.type==='math'});}catch(e){row.errors.push('KaTeX: '+e.message);}
   }
   for(const c of n.children||[])visit(c);
  }visit(tree);
 };}
 try{await compile(normalizeDisplayMath(item.source),{remarkPlugins:[remarkFrontmatter,remarkMath,inspect]});}
 catch(e){
  row.errors.push('MDX parse: '+e.message);
  // Read code fences as Markdown data even when MDX expressions/JSX are invalid.
  // This does not approve or render the rejected MDX source.
  row.fences=[];row.fenceParser='Markdown-only fallback; MDX rejected';
  const tree=unified().use(remarkParse).use(remarkMath).parse(normalizeDisplayMath(item.source));
  function visit(n){if(n.type==='code')row.fences.push({language:n.lang||'text',code:n.value});for(const c of n.children||[])visit(c);}visit(tree);
 }
 for(const b of item.sidecar?.blocks||[])if(b.kind==='derivation')for(const s of b.steps||[]){
  row.sidecarMathSteps++;
  try{katex.renderToString(s.latex,{throwOnError:true,strict:'error',trust:false,displayMode:true});}catch(e){row.errors.push('Sidecar KaTeX: '+e.message);}
 }
 results.push(row);
}
writeFileSync(process.argv[3],JSON.stringify(results,null,2)+'\n');
console.log(JSON.stringify({lessons:results.length,staticPassed:results.filter(r=>!r.errors.length).length}));
