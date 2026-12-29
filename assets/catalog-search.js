'use strict';
(() => {
  const d=document, q=d.getElementById('query'), a=d.getElementById('area'), s=d.getElementById('sort'), f=d.getElementById('format');
  if(!q||!a||!s||!f)return;
  const params=new URLSearchParams(location.search), legacy=a.dataset.aliases?JSON.parse(a.dataset.aliases):{};
  const reset=d.getElementById('clear-filters'), resetAll=d.getElementById('reset-all-filters'), clear=d.getElementById('clear-search'), empty=d.getElementById('no-results'), count=d.getElementById('visible-count'), status=d.getElementById('search-status');
  const stop=new Set(['a','an','the','of','and','or','in','on','for','to','with','by','is','are','at','from']);
  const fold=value=>String(value||'').normalize('NFKD').replace(/\\mathbb\s*\{\s*(\p{L})\s*\}/gu,'$1').replace(/\b([RrCcQqZz])\s*\^\s*\{?(\d+)\}?/g,'$1$2').replace(/\p{M}/gu,'').toLowerCase().replace(/\b([\p{L}]+)[’']s\b/gu,'$1').replace(/[’']/g,'').replace(/ß/g,'ss').replace(/ł/g,'l').replace(/ø/g,'o').replace(/æ/g,'ae').replace(/œ/g,'oe').replace(/[^\p{L}\p{N}]+/gu,' ').trim().replace(/\s+/g,' ');
  const wordList=v=>fold(v).split(' ').filter(Boolean);
  const irregular=new Map([['tori','torus'],['polyhedra','polyhedron'],['tetrahedra','tetrahedron'],['octahedra','octahedron'],['icosahedra','icosahedron'],['vertices','vertex'],['matrices','matrix'],['indices','index'],['axes','axis'],['families','family']]);
  function stems(w){const r=new Set([w]);if(irregular.has(w))r.add(irregular.get(w));if(w.length>4&&w.endsWith('ies'))r.add(w.slice(0,-3)+'y');if(w.length>4&&w.endsWith('es'))r.add(w.slice(0,-2));if(w.length>3&&w.endsWith('s')&&!w.endsWith('ss'))r.add(w.slice(0,-1));return r;}
  // Restricted Damerau–Levenshtein distance: insertion, deletion, substitution,
  // and a single adjacent transposition each cost one. Only long alphabetic
  // words are eligible for fuzzy fallback; numeric expressions stay exact.
  function distance(x,y,limit){if(Math.abs(x.length-y.length)>limit)return limit+1;let pp=null,p=Array.from({length:y.length+1},(_,i)=>i);for(let i=1;i<=x.length;i++){const c=[i];for(let j=1;j<=y.length;j++){let v=Math.min(p[j]+1,c[j-1]+1,p[j-1]+(x[i-1]===y[j-1]?0:1));if(i>1&&j>1&&x[i-1]===y[j-2]&&x[i-2]===y[j-1])v=Math.min(v,pp[j-2]+1);c.push(v);}pp=p;p=c;}return p[y.length];}
  function parse(raw){const phrases=[],loose=[];const re=/["“]([^"”]+)["”]|([^"“”\s]+)/gu;for(const match of raw.matchAll(re)){if(match[1]!==undefined){const phrase=fold(match[1]);if(phrase)phrases.push(phrase);}else loose.push(...wordList(match[2]));}const meaningful=loose.filter(w=>!stop.has(w));return {phrases,tokens:[...new Set(meaningful.length?meaningful:loose)],whole:fold(raw)};}
  const vocabulary=new Set();
  const groups=[...d.querySelectorAll('.card-list')].map(group=>({group,entries:[...group.querySelectorAll(':scope > [data-entry]')].map(el=>{
    const v=el.dataset, title=fold(v.title), area=fold((v.topics?JSON.parse(v.topics):[v.area]).join(' ')), all=fold(v.search), words=new Map();
    // Each token's highest-weight occurrence determines its field score.
    for(const [text,weight] of [[all,3],[area,5],[title,12]])for(const w of text.split(' ')){if(!w)continue;words.set(w,Math.max(weight,words.get(w)||0));vocabulary.add(w);}
    return {el,v,title,area,all,words,topics:v.topics?JSON.parse(v.topics):[v.area],score:0,match:false};
  })}));
  for(const group of groups)group.order=group.entries.slice();
  const entries=groups.flatMap(g=>g.entries), stemCache=new Map([...vocabulary].map(w=>[w,stems(w)]));
  const wordPattern=/^\p{L}+$/u;
  function alternatives(term,fuzzy){const scores=new Map(), types=stems(term);for(const w of vocabulary){let quality=0;if(w===term)quality=4;else if(wordPattern.test(term)&&wordPattern.test(w)){if([...types].some(t=>stemCache.get(w).has(t)))quality=3;else if(term.length>=3&&w.startsWith(term))quality=2;else if(fuzzy&&term.length>=4&&w.length>=4){const max=term.length>=8?2:1,dist=distance(term,w,max);if(dist<=max)quality=1;}}if(quality)scores.set(w,quality);}return scores;}
  function containsPhrase(field,phrase){return (' '+field+' ').includes(' '+phrase+' ');}
  const qcache=new Map();function tokenMatches(term,fuzzy){const k=(fuzzy?'f:':'e:')+term;if(!qcache.has(k)){if(qcache.size>=80)qcache.delete(qcache.keys().next().value);qcache.set(k,alternatives(term,fuzzy));}return qcache.get(k);}
  function evaluate(entry,query,fuzzy){
    if(query.phrases.some(p=>!containsPhrase(entry.all,p)))return false;
    let score=0,weak=0;
    for(const term of query.tokens){const matches=tokenMatches(term,fuzzy);let best=0,bestQuality=0;for(const [w,quality] of matches){const weight=entry.words.get(w);if(!weight)continue;const value=quality*40+weight*quality;if(value>best){best=value;bestQuality=quality;}}if(!best)return false;score+=best;if(bestQuality===1)weak++;}
    // Quoted phrases are exact normalized phrases; unquoted phrase/title matches
    // receive a bonus but cannot bypass the all-token match requirement.
    for(const phrase of query.phrases)score+=containsPhrase(entry.title,phrase)?240:70;
    if(query.whole){if(entry.title===query.whole)score+=1200;else if(containsPhrase(entry.title,query.whole))score+=500;else if(containsPhrase(entry.all,query.whole))score+=80;}
    entry.score=score-weak*600;return true;
  }
  function setOption(el,val,fallback=''){el.value=[...el.options].some(o=>o.value===val)?val:fallback;}
  let browseSort='newest', browseExplicit=false, searchSort=null, wasSearching=false;
  const relevanceOption=[...s.options].find(o=>o.value==='relevance');
  function validBrowse(value){return value&&value!=='relevance'&&[...s.options].some(o=>o.value===value);}
  function applyParams(p){setOption(a,legacy[p.get('area')]||p.get('area')||'');const requested=p.get('sort')==='importance'?'significance':p.get('sort');browseExplicit=!!validBrowse(requested);browseSort=browseExplicit?requested:'newest';searchSort=requested==='relevance'?'relevance':browseExplicit?browseSort:null;wasSearching=false;setOption(s,browseSort,'newest');setOption(f,p.get('format')||'');q.value=p.get('q')||'';}
  applyParams(params);
  function configureOrder(active){if(active){if(!wasSearching)searchSort=searchSort||(browseExplicit?browseSort:'relevance');if(relevanceOption){relevanceOption.hidden=false;relevanceOption.disabled=false;}s.value=searchSort||'relevance';}else{searchSort=null;s.value=browseSort;if(relevanceOption){relevanceOption.hidden=true;relevanceOption.disabled=true;}}wasSearching=active;const field=d.getElementById('catalog-sort-field');if(field)field.hidden=!active&&field.dataset.alwaysHidden==='true';}
  function orderParam(active){return active?(s.value==='relevance'?'':s.value):(s.value==='newest'?'':s.value);}
  function eligible(entry){const v=entry.v;return (!a.value||entry.topics.includes(a.value))&&(!f.value||f.value==='pdf'||f.value==='html'||(f.value==='archive'&&v.package==='1'));}
  let searchActive=false;
  const chronological=(vx,vy,x,y,direction=-1)=>vx.date.localeCompare(vy.date)*direction||(Number(vx.publicationBatch||0)-Number(vy.publicationBatch||0))*direction||vx.title.localeCompare(vy.title)||x.el.id.localeCompare(y.el.id);
  function comparator(x,y){const vx=x.v,vy=y.v,score=searchActive?y.score-x.score:0;
    if(s.value==='relevance')return score||chronological(vx,vy,x,y);
    if(s.value==='significance'){const diff=(vy.significance===''?-1:Number(vy.significance))-(vx.significance===''?-1:Number(vx.significance));return diff||score||chronological(vx,vy,x,y);}
    const direction=s.value==='oldest'?1:-1;
    return vx.date.localeCompare(vy.date)*direction||(Number(vx.publicationBatch||0)-Number(vy.publicationBatch||0))*direction||score||vx.title.localeCompare(vy.title)||x.el.id.localeCompare(y.el.id);
  }
  function refresh(updateURL=false){const raw=q.value.trim(), query=parse(raw), active=!!(query.tokens.length||query.phrases.length);let visible=0, approx=false;searchActive=active;configureOrder(active);
    for(const entry of entries){entry.score=0;entry.match=eligible(entry)&&(!active||evaluate(entry,query,false));if(entry.match)visible++;}
    // Exact/prefix/morphological results always take precedence. Only if none
    // survive the active filters do we allow small, bounded spelling edits.
    if(active&&!visible&&query.tokens.some(t=>t.length>=4&&wordPattern.test(t))){for(const entry of entries){entry.score=0;entry.match=eligible(entry)&&evaluate(entry,query,true);if(entry.match)visible++;}approx=visible>0;}
    for(const state of groups){const {group,entries:items}=state;let inGroup=0;const sorted=items.slice().sort(comparator);for(const entry of sorted){if(entry.el.hidden===entry.match)entry.el.hidden=!entry.match;if(entry.match)inGroup++;}if(sorted.some((entry,i)=>entry!==state.order[i])){const batch=d.createDocumentFragment();for(const entry of sorted)batch.append(entry.el);group.append(batch);state.order=sorted;}const section=group.closest('.topic-group');if(section)section.hidden=!inGroup;}
    for(const btn of d.querySelectorAll('[data-topic]'))btn.setAttribute('aria-pressed',String(btn.dataset.topic===a.value));
    for(const link of d.querySelectorAll('[data-topic-link]')){if(link.dataset.topicLink===a.value)link.setAttribute('aria-current','true');else link.removeAttribute('aria-current');const url=new URL(location.href);for(const [k,v] of [['area',link.dataset.topicLink],['sort',orderParam(active)],['format',f.value],['q',raw]]){if(v)url.searchParams.set(k,v);else url.searchParams.delete(k);}url.hash='all-materials';link.href=url.href;}
    if(count)count.textContent=visible+' research result'+(visible===1?'':'s');if(empty)empty.hidden=!!visible;if(clear)clear.hidden=!q.value;if(resetAll)resetAll.hidden=!(raw||a.value||f.value||s.value!=='newest');
    if(status){const ordering={relevance:'Most relevant matches first.',newest:'Newest first.',oldest:'Oldest first.',significance:'Highest significance first; relevance breaks ties.'}[s.value]||'';status.textContent=approx?'No direct matches. Showing possible spelling matches. '+ordering:active&&visible?'All search terms matched. '+ordering:active?'Try a shorter query, another spelling, or fewer filters.':'';status.hidden=!status.textContent;}
    if(updateURL){const url=new URL(location.href);for(const [k,v] of [['area',a.value],['sort',orderParam(active)],['format',f.value],['q',raw]]){if(v)url.searchParams.set(k,v);else url.searchParams.delete(k);}history.replaceState(null,'',url);}
  }
  let timer=0;function immediate(update=true){clearTimeout(timer);refresh(update);}q.addEventListener('input',()=>{clearTimeout(timer);timer=setTimeout(()=>refresh(true),110);if(clear)clear.hidden=!q.value;});q.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();immediate();}if(e.key==='Escape'&&q.value){e.preventDefault();q.value='';immediate();}});[a,f].forEach(el=>el.addEventListener('change',()=>immediate()));s.addEventListener('change',()=>{if(wasSearching)searchSort=s.value;if(s.value!=='relevance'){browseSort=s.value;browseExplicit=true;}immediate();});
  d.querySelectorAll('[data-topic]').forEach(btn=>btn.addEventListener('click',()=>{a.value=btn.dataset.topic;immediate();}));d.querySelectorAll('[data-card-area]').forEach(btn=>btn.addEventListener('click',()=>{a.value=btn.dataset.cardArea;immediate();}));
  function resetFilters(){q.value='';a.value='';s.value='newest';browseSort='newest';browseExplicit=false;searchSort=null;wasSearching=false;f.value='';immediate();q.focus();}if(reset)reset.addEventListener('click',resetFilters);if(resetAll)resetAll.addEventListener('click',resetFilters);if(clear)clear.addEventListener('click',()=>{q.value='';immediate();q.focus();});
  window.addEventListener('popstate',()=>{applyParams(new URLSearchParams(location.search));immediate(false);});refresh();
})();
