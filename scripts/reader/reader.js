'use strict';
const $=s=>document.getElementById(s);
const store=JSON.parse($('data').textContent);
$('data').remove();
const {meta,pages}=store;
const html=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const map=new Map(pages.map(x=>[x.key,x])), files=new Map(pages.map(x=>[x.file,x]));
const archived=new Map(Object.entries(meta.archive||{}));
const tracks=new Map(meta.tracks.map(t=>[t.id,t]));
const paper=t=>files.get(t.local.split('#')[0]);
const root=files.get('README.md'), queue=[], sections=[];
const add=(title,items)=>{if(items.length){sections.push({title,items});queue.push(...items)}};
const link=(caption,file)=>({label:caption,href:file==='README.md'?'home':files.get(file).key,file});
const overview=[link('研究导读','README.md'),link('清单与边界','TRACKS.md')];
if(files.has('REVIEW.md'))overview.splice(1,0,link('独立审阅与文献','REVIEW.md'));
if(files.has('BERGMAN.md'))overview.splice(2,0,link('Bergman 谱半径推论','BERGMAN.md'));
if(files.has('SELECTION.md'))overview.push(link('取舍与去向统计','SELECTION.md'));
if(files.has('NOTE.en.md'))overview.push(link('English research note','NOTE.en.md'));
overview.push(link('复核说明','CHECKS.md'));
add('阅读入口',overview);
function row(t){
  const m=t.claim.split('　');
  let title=m.length>1?m[0].replace(/^[IVX]+\s+/,''):m[0];
  if(!title || /^[IVX]+$/.test(title)) title=m.at(-1).slice(0,34);
  const core=['固定参数下的高度下界','带符号乘积与指数','有限高度判据','联合势函数与方差','互补配对与对照系统','有限恒等式','跨长度筛查','两种时钟与末点'];
  if(t.id.startsWith('C'))title=core[Number(t.id.slice(1))-1];
  if(t.status==='待证')title=m.at(-1).slice(0,44);
  const p=paper(t);
  return {label:title,href:t.id,file:p?.file||t.local,code:t.id,tier:t.tier,status:t.status,query:(t.id+' '+t.claim+' '+t.limit).toLowerCase()};
}
for(const s of meta.groups)add(s.title,s.ids.map(id=>row(tracks.get(id))));
add('证明资料',meta.tracks.filter(t=>t.tier==='support').map(row));
add('同页附带',meta.tracks.filter(t=>t.tier==='same-page').map(row));
add('补充原稿',pages.filter(p=>p.file.startsWith('assets/')&&!p.ids.length).map(p=>({label:p.title,href:p.key,file:p.file,tier:'support'})));
const unique=[...new Map(queue.map(x=>[x.file,x])).values()];
const eqByNum=new Map();
for(const p of pages)for(const tag of p.numbers){
  if(!/^\d+[a-z]*$/.test(tag))continue;
  if(!eqByNum.has(tag))eqByNum.set(tag,[]);
  eqByNum.get(tag).push(p);
}
const eqId=(p,tag)=>(eqByNum.get(tag)?.length>1?p.key+'-':'')+'eq-'+tag;
let filter='all',current='',curfile='',curTrack='';
function archivedRow(t){return {label:t.claim,code:t.id+' · 仅存索引',href:t.id,file:t.path,tier:'support'}}
function findOwner(p,tag){
  if(!p)return '';
  const manual={'218':'T93','219':'T93','220':'T94','221':'T95','222':'T95','1539':'T568','1540':'T569','1541':'T569','1546':'T571','1547':'T572','1548':'T573','1549':'T573'};
  if(manual[tag]&&p.ids.includes(manual[tag]))return manual[tag];
  for(const id of p.ids){
    const nums=(tracks.get(id).equations||'').match(/\d+/g)?.map(Number);
    if(nums?.length&&+tag>=nums[0]&&+tag<=nums.at(-1))return id;
  }
  return '';
}
$('signet').textContent=meta.key==='Lite'?'MAIN  /  主线':'专题  '+meta.key;
$('size').textContent=meta.primary.length+' 个主线编号';
$('ledger').href='#'+files.get('TRACKS.md').key;
$('check').href='#'+files.get('CHECKS.md').key;
function menu(open){
  document.body.classList.toggle('menu',open);
  $('toggle').setAttribute('aria-expanded',String(open));
  $('toggle').textContent=open?'关闭目录':'目录与检索';
}
function update(){
  const val=$('q').value.trim().normalize('NFKC').toLowerCase();
  const eq=val.match(/^(?:式\s*|eq[-. ]*)?\(?\s*(\d+[a-z]?)\s*\)?$/);
  const tid=val.match(/^([tc])\s*0*(\d+)$/);
  let rows='',count=0,firstActive=false;
  function format(r){
    let active=r.href===current||r.href===curTrack||(!firstActive&&r.file===curfile&&!tracks.has(current)&&!curTrack);
    if(active)firstActive=true;
    let badge=r.status==='待证'?' <span class="wait">待证</span>':'';
    count++;
    return '<a href="#'+r.href+'"'+(active?' aria-current="page"':'')+'>'+(r.code?'<span class="itemcode">'+html(r.code)+badge+'</span>':'')+html(r.label)+'</a>';
  }
  if(val){
    const matches=[];
    if(eq){
      for(const p of eqByNum.get(eq[1])||[]){
        matches.push({label:p.title,href:eqId(p,eq[1]),file:p.file,code:'式 ('+eq[1]+')',tier:p.ids.some(i=>tracks.get(i).tier==='main')?'main':'support'});
      }
    } else if(tid) {
      const ID=tid[1].toUpperCase()+tid[2].padStart(2,'0');
      const t=tracks.get(ID);
      if(t)matches.push(row(t));
      else if(archived.has(ID))matches.push(archivedRow(archived.get(ID)));
    } else {
      const used=new Set();
      for(const x of queue)if(x.query?.includes(val)){matches.push(x);used.add(x.file)}
      for(const p of pages)if(!used.has(p.file)&&p.query.includes(val)){
        matches.push({label:p.title,href:p.key,file:p.file,code:p.ids.join(' · '),tier:p.ids.some(i=>tracks.get(i).tier==='main')?'main':'support'});
      }
    }
    if(!eq&&!tid)for(const t of archived.values()){
      if((t.claim+' '+t.limit).toLowerCase().includes(val))matches.push(archivedRow(t));
    }
    rows+=matches.filter(x=>filter==='all'||x.tier===filter||(filter==='support'&&x.tier==='same-page')).map(format).join('');
    if(count)rows='<p>'+count+' 条匹配</p>'+rows;
    if(!rows) rows='<p>未找到结果，请切换到全部或缩短关键词。</p>';
  }else{
    for(const g of sections){
      const group=g.items.filter(x=>filter==='all'||x.tier===filter||(filter==='support'&&x.tier==='same-page'));
      if(group.length)rows+='<p>'+html(g.title)+'</p>'+group.map(format).join('');
    }
  }
  $('list').innerHTML=rows;
}
function tree(){
  let svg='<svg viewBox="0 0 210 230" aria-hidden="true" stroke="currentColor" fill="none">';
  function branch(x,y,h,r,n){
    svg+='<circle cx="'+x+'" cy="'+y+'" r="'+(n?3.8:2.4)+'" fill="currentColor"/>';
    if(n)for(const sign of [-1,1]){
      const xx=x+sign*r,yy=y-h;
      svg+='<path d="M'+x+' '+y+'L'+xx+' '+yy+'" stroke-width="1.6"/>';
      branch(xx,yy,h-4,r*.51,n-1);
    }
  }
  branch(104,207,52,47,4);return svg+'</svg>';
}
function show(){
  const hash=decodeURIComponent(location.hash.slice(1))||'home';
  if(hash==='content'){$('content').focus();return}
  current=hash;
  const indexed=archived.get(hash);
  const t=tracks.get(hash);
  const eq=hash.match(/^(?:(doc-\d+)-)?eq-(\d+[a-z]?)$/);
  let p=t?paper(t):map.get(hash);
  if(eq)p=eq[1]?map.get(eq[1]):eqByNum.get(eq[2])?.[0];
  if(!p&&!t&&!indexed){current='home';p=root}
  curfile=p?.file||t?.local||indexed.path;
  curTrack=eq?findOwner(p,eq[2]):'';
  if(p===root)current='home';
  $('crumb').textContent=p===root?'研究资产库   /   '+meta.snapshot:(t?t.id+'   /   '+t.status+'   /   ':'')+(p?.file.split('/').at(-1)||'原始 PDF');
  if(indexed)$('crumb').textContent='精简版索引　/　'+indexed.id+'　/　'+indexed.tier;
  $('raw').textContent=indexed?'去向表 ↗':p?'Markdown ↗':'查看原页 ↗';
  $('raw').href=indexed?'decisions.csv':p?.file||t.local;
  $('raw').target='_blank';
  $('raw').rel='noopener';
  $('hero').innerHTML='';
  const body=$('article');
  if(p){
    body.innerHTML=p.html;
    if(p===root){
      $('hero').innerHTML=tree()+'<span>'+(meta.key==='Lite'?'COLLATZ MAIN':'STUDY  '+html(meta.key))+'   /   '+meta.snapshot+'</span><h1>'+html(meta.title)+'</h1><p>'+html(meta.tagline)+'</p><div class="stats"><a href="'+$('ledger').getAttribute('href')+'">'+meta.primary.length+' 个主线编号</a><a href="'+$('check').getAttribute('href')+'">复核方法</a><a href="library/sources.csv">来源表 ↗</a></div>';
      body.querySelector('h1')?.remove();
      body.querySelector('p')?.remove();
      const nav=body.querySelector('p');
      if(nav?.querySelector('a[href="#home"]')){
        const english=nav.querySelector('a[href="#'+files.get('NOTE.en.md')?.key+'"]');
        if(english)nav.replaceChildren(english);else nav.remove();
      }
    }
  }else{
    if(indexed){
      const t=indexed;
      const pairs=[['原状态',t.status],['精简处理',t.reason],['原复盘',t.review],['对照入口',t.compare],['原路径',t.path],['原件 SHA-256',t.source_sha256]];
      const value=(label,v)=>label==='对照入口'?html(v).replace(/T\d+/g,id=>tracks.has(id)?'<a href="#'+id+'">'+id+'</a>':id):html(v);
      body.innerHTML='<h1>'+html(t.id)+'　仅存索引</h1><p>'+html(t.claim)+'</p><blockquote>'+html(t.limit)+'</blockquote>'+
        '<div class="tablebox"><table><tbody>'+pairs.filter(([k,v])=>v).map(([k,v])=>'<tr><th>'+k+'</th><td>'+value(k,v)+'</td></tr>').join('')+
        '</tbody></table></div><p>此处保留摘要和原库定位。同类入口供比较，不推定逻辑等价。</p>'+
        (t.id==='T221'?'<p>查找式 (221) 请选择 <a href="#eq-221">T95 的公式 (221)</a>。</p>':'');
    }else body.innerHTML='<h1>'+t.id+'　'+html(t.claim)+'</h1><p>'+html(t.limit)+'</p><p><a target="_blank" rel="noopener" href="'+t.local+'">打开随库原始 PDF 对应页 ↗</a></p>';
  }
  document.title=(p===root?'':(t?t.id+' · ':''))+meta.title+' · 考拉兹研究';
  const index=unique.findIndex(x=>x.file===curfile);
  const jump=(x,dir)=>x?'<a href="#'+x.href+'">'+(dir<0?'← ':'')+html((x.code||'')+' '+x.label)+(dir>0?' →':'')+'</a>':'<span></span>';
  $('next').innerHTML=indexed?'<a href="#home">← 返回导读</a><a href="decisions.csv">逐项去向表 ↗</a>':jump(unique[index-1],-1)+jump(unique[index+1],1);
  $('foot').innerHTML='<span>本地研究稿　·　独立快照　·　'+meta.snapshot+'</span><a href="#home">返回导读 ↑</a>';
  menu(false);
  update();
  const a=$('list').querySelector('[aria-current=page]');
  if(a){const d=a.getBoundingClientRect().top-$('list').getBoundingClientRect().top;if(d<0||d+a.offsetHeight>$('list').clientHeight)$('list').scrollTop+=d-35}
  window.scrollTo(0,0);
  let aim;
  if(eq)aim=$(hash);
  if(t&&p){
    const regex=new RegExp('(^|[^A-Za-z0-9])'+t.id+'(?![0-9])');
    aim=Array.from(body.querySelectorAll('h2,h3,p>strong:first-child')).find(x=>regex.test(x.textContent));
    if(!aim&&t.equations){
      const tag=t.equations.match(/\((\d+[a-z]?)\)/)?.[1];
      if(tag)aim=$(eqId(p,tag));
    }
  }
  if(aim){aim.classList.add('marked');aim.scrollIntoView({block:'start'})}
}
$('q').addEventListener('input',()=>{update();$('list').scrollTop=0});
$('q').addEventListener('keydown',e=>{if(e.key==='Enter')$('list').querySelector('a')?.click()});
for(const b of document.querySelectorAll('[data-filter]'))b.onclick=()=>{
  filter=b.dataset.filter;
  for(const v of document.querySelectorAll('[data-filter]'))v.setAttribute('aria-pressed',String(v===b));
  update();$('list').scrollTop=0;
};
$('toggle').onclick=()=>menu(!document.body.classList.contains('menu'));
$('dimmer').onclick=()=>menu(false);
$('print').onclick=()=>window.print();
document.addEventListener('click',ev=>{
  const a=ev.target.closest('a[href^="#"]');
  if(a&&a.hash===location.hash){ev.preventDefault();show()}
});
document.addEventListener('keydown',ev=>{
  if(ev.key==='Escape')menu(false);
  if(ev.key==='/'&&document.activeElement!==$('q')){
    ev.preventDefault();if(matchMedia('(max-width:850px)').matches)menu(true);$('q').focus();
  }
});
window.addEventListener('hashchange',show);
show();
