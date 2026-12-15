// Convert local Markdown to a single offline reader per edition.
// Build-only dependencies. Every formula is parsed here, never on the client.
'use strict';
const fs = require('node:fs'), path = require('node:path');
const katex = require('katex');
const {marked} = require('marked');
if (katex.version !== '0.19.1' || require('marked/package.json').version !== '18.4.2') throw Error('Unexpected renderer version');
const {meta,docs} = JSON.parse(fs.readFileSync(0,'utf8'));
const esc = v => String(v).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const refs = new Map(meta.tracks.map(t=>[t.id,t]));
marked.use({renderer:{html({text}) {return esc(text);}}});
const paths = Object.keys(docs);
const ids = new Map(paths.map((p,i)=>[p,p==='REVIEW.md'?'review':p==='BERGMAN.md'?'bergman':'doc-'+i]));
const eqs = new Map(), cache = new Map(), failures=[];
const occurring = new Map();
for(const doc of Object.values(docs)) {
  for(const hit of doc.matchAll(/\\tag\{(\d+[a-z]*)\}/g)) occurring.set(hit[1],(occurring.get(hit[1])||0)+1);
}
let formulas = 0, blocks = 0;
function convert(p,body) {
  const nodes=[], numbers=[];
  const stash = html => {
    const i = nodes.push(html)-1;
    return 'ZQXFORM'+i+'XQZ';
  };
  const top = body.split('\n')[0].replace(/^#\s*/,'');
  const tags = meta.tracks.filter(x=>x.local.split('#')[0]===p);
  let text = body.replace(/\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g,(_,big,small,offset)=>{
    let tex = (big || small).trim(), tag = '';
    const raw = tex.replace(/\\tag\{([^{}]+)\}/g,(_,s)=>{
      if(tag) throw Error('Two tags in '+p);
      tag=s;
      numbers.push(tag);
      return '';
    });
    let v;
    const key=(big?'b':'s')+raw;
    try {
      if(!cache.has(key)) cache.set(key,katex.renderToString(raw,{displayMode:!!big,output:'mathml',throwOnError:true,strict:'ignore',trust:false}));
      v=cache.get(key);
    } catch(e) {
      failures.push([p,body.slice(0,offset).split('\n').length,e.message.slice(0,170),raw.slice(0,130)]);
      v='<code>'+esc(tex)+'</code>';
    }
    formulas++;
    if(!big) return stash(v);
    blocks++;
    const id=(occurring.get(tag)>1 ? ids.get(p)+'-' : '')+'eq-'+tag;
    const ordinary = /^[0-9]+[a-z]*$/.test(tag);
    if(ordinary && eqs.has(id)) throw Error('Repeated equation '+tag+' in '+p);
    if(ordinary) eqs.set(id,ids.get(p));
    const nr=tag? (ordinary?'<a class="number" href="#'+id+'">('+esc(tag)+')</a>':'<span class="number">('+esc(tag)+')</span>'):'';
    return stash('<span class="formula"'+(ordinary?' id="'+id+'"':'')+'><span class="scrollmath">'+v+'</span>'+nr+'</span>');
  });
  let html=marked.parse(text,{gfm:true,async:false});
  html=html.replace(/ZQXFORM(\d+)XQZ/g,(_,i)=>nodes[Number(i)]);
  if(html.includes('ZQXFORM') || html.includes('XQZ')) throw Error('Unrestored expression in '+p);
  html=html.replace(/<table>/g,'<div class="tablebox"><table>').replace(/<\/table>/g,'</table></div>');
  html=html.replace(/href="([^"]+)"/g,(_,u)=>{
    if(/^https?:\/\//.test(u)) return 'href="'+u+'" target="_blank" rel="noreferrer noopener"';
    if(u.startsWith('#')) return _;
    const [goal,fragment] = u.split('#');
    const full = path.posix.normalize(path.posix.join(path.posix.dirname(p),decodeURIComponent(goal)));
    if(full === 'index.html') return 'href="#home"';
    if(ids.has(full)) return 'href="#'+ids.get(full)+'"';
    if(full.startsWith('../') || full.startsWith('/') || full.includes(':')) throw Error('Unsafe local path '+full);
    return 'href="'+full+(fragment?'#'+fragment:'')+'" target="_blank" rel="noopener"';
  });
  // A proposition link should reach that proposition, even on a shared page.
  html=html.replace(/<a href="#(doc-\d+)">([CT]\d+)<\/a>/g,(all,k,id)=>{
    const t=refs.get(id);
    return t && ids.get(t.local.split('#')[0])===k?'<a href="#'+id+'">'+id+'</a>':all;
  });
  if(/<script\b|onerror=|src=["']https?:/i.test(html)) throw Error('Unexpected active content '+p);
  return {file:p,key:ids.get(p),title:top,ids:tags.map(t=>t.id),numbers,html,
    query:body.replace(/\s+/g,' ').toLowerCase()};
}
const pages=paths.map(p=>convert(p,docs[p]));
if(failures.length) {
  process.stderr.write('Math errors '+failures.length+'\n'+JSON.stringify(failures.slice(0,16),null,1)+'\n');
  process.exit(9);
}
if(process.argv.includes('--fragments')){
  process.stdout.write(JSON.stringify(pages.map(p=>p.html)));
  process.exit(0);
}
if(process.argv.includes('--test')){
  process.stdout.write(JSON.stringify({formulas,blocks,tags:eqs.size,pages:pages.length}));
  process.exit(0);
}
const layout=fs.readFileSync(path.join(__dirname,'reader.html'),'utf8');
const logic=fs.readFileSync(path.join(__dirname,'reader.js'),'utf8').replace(/\r\n?/g,'\n');
const scriptHash=require('node:crypto').createHash('sha256').update(logic).digest('base64');
const payload={meta,pages,formulas,blocks,tags:eqs.size};
const out = layout
  .replaceAll('@@TITLE@@',()=>esc(meta.title))
  .replaceAll('@@ACCENT@@',()=>meta.accent)
  .replace('@@STYLE@@',()=>fs.readFileSync(path.join(__dirname,'reader.css'),'utf8'))
  .replace('@@HASH@@',()=>scriptHash)
  .replace('@@LOGIC@@',()=>logic)
  .replace('@@DATA@@',()=>JSON.stringify(payload).replace(/<\//g,'<\\/').replace(/<!--/g,'\\u003c!--'));
process.stdout.write(out);
