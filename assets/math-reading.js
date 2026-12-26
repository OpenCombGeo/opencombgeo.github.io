/* Progressive native MathML: no network requests and no changes to TeX annotations.
   Reflow at outer operators or explicit author spacing; all other structures stay intact. */
'use strict';
(() => {
  const MATH = 'http://www.w3.org/1998/Math/MathML';
  const create = tag => document.createElementNS(MATH,tag);
  const formulae = [];
  const visibleWidth = el => el.getBoundingClientRect().width;
  const relation = new Set(['=','<','>','≤','≥','≠','≈','≃','∼','≲','≳','⇒','⇔','⟹','⟺','≡','∝','∈','∉','⊆','⊂','×','+','−','–','±','∓']);
  const fences = new Map([['(',')'],['[',']'],['{','}'],['⟨','⟩'],['⌈','⌉'],['⌊','⌋']]);
  const closers = new Set(fences.values());
  function splitPoints(children) {
    const stack = [];
    const pts = [0];
    let last = '';
    children.forEach((el,index) => {
      const base = ['msub','msup','msubsup'].includes(el.localName) ? el.firstElementChild : el;
      const operator = base?.localName === 'mo' && (base===el || base.getAttribute('form')==='postfix');
      const t = operator ? base.textContent.trim() : '';
      const fencedBar = (t==='|' || t==='∣' || t==='‖' || t==='∥') &&
        (base.getAttribute('fence') === 'true' || base.getAttribute('stretchy') === 'true' || base.hasAttribute('form'));
      if (fencedBar) {
        const form=base.getAttribute('form');
        if (form==='postfix' || (form!=='prefix' && stack.at(-1)===t)) {
          if(stack.at(-1)===t)stack.pop();
        } else stack.push(t);
      }
      if (t===':' && stack.length===1 && stack[0]==='}' && index+1<children.length)pts.push(index+1);
      if (!stack.length && index && index < children.length-1) {
        const wideSpace = el.localName === 'mspace' && /^\d+(?:\.\d+)?em$/.test(el.getAttribute('width')||'') &&
          Number.parseFloat(el.getAttribute('width')) >= 1;
        if (wideSpace || t===',') pts.push(index+1);
        else if (relation.has(t) && !relation.has(last) && !fences.has(last) && !fencedBar) pts.push(index);
      }
      if (fences.has(t)) stack.push(fences.get(t));
      if (closers.has(t) && stack.at(-1)===t) stack.pop();
      if (el.localName!=='mspace')last=t;
    });
    pts.push(children.length);
    return [...new Set(pts)].sort((a,b)=>a-b);
  }
  function flatten(node){
    const kids=[...node.children];
    if(kids.length===1 && kids[0].localName==='mrow' &&
       [...kids[0].attributes].every(a=>a.name==='xmlns'))return flatten(kids[0]);
    return kids;
  }
  function reflow(math, semantics, row, available) {
    const annotation=semantics.querySelector('annotation')?.textContent||'';
    const isAligned=row.localName==='mtable' && /\\begin\{(?:aligned|align\*?|split|gathered|gather\*?)\}/.test(annotation)
      && [...row.children].every(tr=>tr.localName==='mtr' && [...tr.children].every(td=>td.localName==='mtd'));
    const lines=isAligned ? [...row.children].map(tr=>[...tr.children].flatMap(flatten))
      : row.localName==='mrow' ? [flatten(row)] : [];
    if(!lines.length || lines.some(tokens=>!tokens.length))return;
    const measuring=create('mrow');
    const originalWidth=visibleWidth(math);
    semantics.replaceChild(measuring,row);
    const fragments=[];
    const width=()=>Math.max(visibleWidth(math),semantics.firstElementChild.getBoundingClientRect().width);
    for(const tokens of lines){
      const points=splitPoints(tokens);
      const group=(i,j) => {
        const g=create('mrow');
        g.append(...tokens.slice(i,j).map(x=>x.cloneNode(true)));
        return g;
      };
      if(points.length>48){fragments.push(group(0,tokens.length));continue;}
      // Pack successive safe chunks at full font size.
      let start=0;
      for(let i=1;i<points.length;i++){
        const end=points[i];
        measuring.replaceChildren(...tokens.slice(start,end).map(x=>x.cloneNode(true)));
        if(width()>available && i>1 && points[i-1]>start){
          fragments.push(group(start,points[i-1]));
          start=points[i-1];
        }
      }
      fragments.push(group(start,tokens.length));
    }
    if(fragments.length<2){semantics.replaceChild(row,measuring);return;}
    const table=create('mtable');
    table.setAttribute('columnalign','left');
    table.setAttribute('rowspacing','.38em');
    table.classList.add('ocg-math-continuation');
    for(const g of fragments){
      const tr=create('mtr'),td=create('mtd');
      td.setAttribute('columnalign','left');
      td.append(g);tr.append(td);table.append(tr);
    }
    semantics.replaceChild(table,measuring);
    if(width()>=originalWidth-.5)semantics.replaceChild(row,table);
  }
  function nestedReflow(math, semantics, available) {
    // Limit this pass to already-wide equations. Preserve outer delimiters
    // and fraction/radical structure; only replace a breakable inner row.
    const original=semantics.firstElementChild;
    const clone=original.cloneNode(true);
    semantics.replaceChild(clone,original);
    const rows=[...(clone.localName==='mrow'?[clone]:[]),...clone.querySelectorAll('mrow')].reverse().slice(0,40);
    for(const row of rows) {
      if(!row.isConnected || visibleWidth(row)<=available*.9)continue;
      const children=[...row.children];
      const first=children[0]?.localName==='mo'&&children[0].textContent.trim();
      const last=children.at(-1)?.localName==='mo'&&children.at(-1).textContent.trim();
      const guarded=fences.get(first)===last;
      const units=guarded?children.slice(1,-1):children;
      const points=splitPoints(units);
      if(points.length<3 || points.length>50)continue;
      const budget=available*(guarded ? .78 : .86);
      const groups=[];
      let start=0;
      for(let j=1;j<points.length;j++){
        const end=points[j], a=units[start]?.getBoundingClientRect(), b=units[end-1]?.getBoundingClientRect();
        if(a&&b&&b.right-a.left>budget&&points[j-1]>start){
          groups.push(units.slice(start,points[j-1]));start=points[j-1];
        }
      }
      groups.push(units.slice(start));
      if(groups.length<2)continue;
      const table=create('mtable');
      table.classList.add('ocg-math-continuation');
      for(const group of groups){
        const tr=create('mtr'),td=create('mtd'),inner=create('mrow');
        inner.append(...group.map(token=>token.cloneNode(true)));td.append(inner);tr.append(td);table.append(tr);
      }
      const before=visibleWidth(math);
      row.replaceChildren(...(guarded?[children[0],table,children.at(-1)]:[table]));
      if(visibleWidth(math)>=before-.5)row.replaceChildren(...children);
      if(visibleWidth(math)<=available)break;
    }
  }
  for(const math of document.querySelectorAll('main math')){
    const display=math.getAttribute('display')==='block';
    let frame=math.parentElement;
    if(!frame.matches('.math-x,.projective-inline,.ocg-math')){
      frame=document.createElement('span');
      math.before(frame);frame.append(math);
    }
    frame.classList.add('ocg-math',display?'ocg-math-display':'ocg-math-inline');
    const semantics=math.querySelector(':scope > semantics')||math;
    // Older notes use direct tokens, an inferred MathML row. Make that row
    // explicit only when a wide formula actually needs reflow.
    if(frame.getAttribute('aria-label')?.toLowerCase().includes('scroll horizontally')){
      for(const attr of ['aria-label','role','tabindex'])frame.removeAttribute(attr);
    }
    formulae.push({math,frame,display,semantics,original:semantics.firstElementChild});
  }
  if(!formulae.length)return;
  function fit(item){
    const {math,frame,display,semantics}=item;
    if(!frame.getClientRects().length)return;
    frame.classList.remove('ocg-math-wide','ocg-math-fit');
    math.style.removeProperty('--ocg-math-scale');
    if(item.original && semantics.firstElementChild!==item.original){
      semantics.replaceChild(item.original,semantics.firstElementChild);
    }
    if(!display && frame.closest('td,th'))return;
    const parent=frame.parentElement;
    // The logical content width matters for a card column, table cell, or theorem,
    // not just for the browser viewport.
    let containing=parent;
    while(containing!==document.body && (getComputedStyle(containing).display==='inline'||containing.clientWidth===0))
      containing=containing.parentElement;
    const cs=getComputedStyle(containing);
    const content=containing.clientWidth-parseFloat(cs.paddingLeft||0)-parseFloat(cs.paddingRight||0);
    if(!display && visibleWidth(math)<=content-3)return;
    if(!display)frame.classList.add('ocg-math-wide');
    const available=frame.clientWidth-parseFloat(getComputedStyle(frame).paddingLeft||0)-parseFloat(getComputedStyle(frame).paddingRight||0);
    if(available>35 && visibleWidth(math)>available+2 && item.original){
      if(semantics===math && math.children.length>1){
        const row=create('mrow');
        row.append(...math.childNodes);
        math.append(row);
        item.original=row;
      }
      reflow(math,semantics,item.original,available);
    }
    if(available>35 && visibleWidth(math)>available/.79 && semantics.firstElementChild){
      nestedReflow(math,semantics,available);
    }
    if(available>35 && visibleWidth(math)>available-2){
      frame.classList.add('ocg-math-fit');
      let scale=1;
      for(let retry=0;retry<3;retry++){
        const width=visibleWidth(math);
        if(width<=available-5)break;
        scale*= (available-7)/width;
        math.style.setProperty('--ocg-math-scale',String(scale));
      }
    }
  }

  const tables=[...new Set(formulae.map(f=>f.frame.closest('table')).filter(Boolean))];
  function fitTables(){
    for(const table of tables){
      if(table.scrollWidth>table.clientWidth+3){
        if(!table.hasAttribute('tabindex')) {table.tabIndex=0;table.dataset.ocgScrollTab='';}
        if(!table.hasAttribute('aria-description')) {table.setAttribute('aria-description','Scroll horizontally to read all table columns');table.dataset.ocgScrollDescription='';}
      }else{
        if('ocgScrollTab' in table.dataset){table.removeAttribute('tabindex');delete table.dataset.ocgScrollTab;}
        if('ocgScrollDescription' in table.dataset){table.removeAttribute('aria-description');delete table.dataset.ocgScrollDescription;}
      }
    }
  }
  function fitAll(){formulae.forEach(fit);fitTables();}
  let pending;
  function queue(){
    cancelAnimationFrame(pending);
    pending=requestAnimationFrame(fitAll);
  }
  window.addEventListener('resize',queue,{passive:true});
  document.addEventListener('toggle',queue,true);
  document.addEventListener('change',queue,true);
  document.addEventListener('input',queue,true);
  document.fonts.ready.then(queue);
  fitAll();
})();
