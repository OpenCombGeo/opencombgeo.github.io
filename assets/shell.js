'use strict';
(() => {
  const d=document, q=d.getElementById('query'), a=d.getElementById('area'), s=d.getElementById('sort'), f=d.getElementById('format');
  if(q && a && s && f){
    const params=new URLSearchParams(location.search);
    const legacy=a.dataset.aliases?JSON.parse(a.dataset.aliases):{};
    function setOption(el,val){if([...el.options].some(o=>o.value===val))el.value=val;}
    setOption(a,legacy[params.get('area')]||params.get('area')||'');
    setOption(s,params.get('sort')==='importance'?'significance':params.get('sort')||'newest');
    setOption(f,params.get('format')||'');q.value=params.get('q')||'';
    const groups=[...d.querySelectorAll('.card-list')].map(group=>({group,entries:[...group.querySelectorAll(':scope > [data-entry]')]}));
    const reset=d.getElementById('clear-filters'), empty=d.getElementById('no-results'), count=d.getElementById('visible-count');
    function comparator(x,y){
      if(s.value==='title')return x.dataset.title.localeCompare(y.dataset.title);
      if(s.value==='topic'){const c=x.dataset.area.localeCompare(y.dataset.area);if(c)return c;}
      if(s.value==='significance'){
        const xx=x.dataset.significance,yy=y.dataset.significance, diff=(yy===''?-1:Number(yy))-(xx===''?-1:Number(xx));
        if(diff)return diff;
      }
      const direction=s.value==='oldest'?1:-1;
      const cmp=x.dataset.date.localeCompare(y.dataset.date)*direction;
      const batch=(Number(x.dataset.publicationBatch||0)-Number(y.dataset.publicationBatch||0))*direction;
      return cmp||batch||x.dataset.title.localeCompare(y.dataset.title)||x.id.localeCompare(y.id);
    }
    let previous='';
    function refresh(updateURL=false){
      const term=q.value.toLocaleLowerCase().trim();let visible=0;
      for(const {group,entries} of groups){
        if(previous!==s.value){entries.sort(comparator);const batch=d.createDocumentFragment();for(const el of entries)batch.append(el);group.append(batch);}
        let inGroup=0;
        for(const entry of entries){
          const v=entry.dataset;
          entry.hidden=!(v.search.toLocaleLowerCase().includes(term)&&(!a.value||(v.topics?JSON.parse(v.topics):[v.area]).includes(a.value))&&(!f.value||f.value==='pdf'||f.value==='html'||(f.value==='archive'&&v.package==='1')));
          if(!entry.hidden)inGroup++;
        }
        visible+=inGroup;const section=group.closest('.topic-group');if(section)section.hidden=!inGroup;
      }
      previous=s.value;
      for(const btn of d.querySelectorAll('[data-topic]'))btn.setAttribute('aria-pressed',String(btn.dataset.topic===a.value));
      for(const link of d.querySelectorAll('[data-topic-link]')){if(link.dataset.topicLink===a.value)link.setAttribute('aria-current','true');else link.removeAttribute('aria-current');}
      if(count)count.textContent=visible+' research result'+(visible===1?'':'s');
      if(empty)empty.hidden=!!visible;
      if(updateURL){const url=new URL(location.href);for(const [k,v] of [['area',a.value],['sort',s.value==='newest'?'':s.value],['format',f.value],['q',q.value.trim()]]){if(v)url.searchParams.set(k,v);else url.searchParams.delete(k);}history.replaceState(null,'',url);}
    }
    q.addEventListener('input',()=>refresh(true));[a,s,f].forEach(el=>el.addEventListener('change',()=>refresh(true)));
    d.querySelectorAll('[data-topic]').forEach(btn=>btn.addEventListener('click',()=>{a.value=btn.dataset.topic;refresh(true);}));
    d.querySelectorAll('[data-card-area]').forEach(btn=>btn.addEventListener('click',()=>{a.value=btn.dataset.cardArea;refresh(true);}));
    if(reset)reset.addEventListener('click',()=>{q.value='';a.value='';s.value='newest';f.value='';refresh(true);q.focus();});
    refresh();
  }
  const ev=d.getElementById('verify-filter');
  if(ev){ev.addEventListener('change',()=>{for(const panel of d.querySelectorAll('[data-evidence]'))panel.hidden=ev.value!=='all'&&panel.dataset.evidence!==ev.value;});}
  for(const b of d.querySelectorAll('[data-copy-bibtex]')){
    const code=d.getElementById(b.dataset.copyBibtex);
    if(!code)continue;b.hidden=false;
    b.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(code.textContent);b.textContent='Copied';}catch{b.textContent='Select and copy the BibTeX text';}});
  }
  for(const b of d.querySelectorAll('button.copy'))b.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(b.previousElementSibling.textContent);b.textContent='Copied';}catch{b.textContent='Select and copy the BibTeX text';}});
})();
