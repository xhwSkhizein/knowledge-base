(()=>{
  const root=document.documentElement, toggle=document.querySelector('#theme-toggle');
  toggle?.addEventListener('click',()=>{const mode=root.dataset.theme==='dark'?'light':'dark';root.dataset.theme=mode;try{localStorage.setItem('wiki-theme',mode)}catch{}});
  const dialog=document.querySelector('#search-dialog'), input=document.querySelector('#search-input'), results=document.querySelector('#search-results'), status=document.querySelector('#search-status');
  let index=null, loading=null, trigger=null;
  const norm=s=>String(s??'').normalize('NFKC').toLocaleLowerCase();
  function ensure(){if(index)return Promise.resolve(index);if(!loading)loading=fetch('/static/search-index.json').then(r=>{if(!r.ok)throw Error('error');return r.json()}).then(data=>{index=data;return data}).catch(e=>{loading=null;throw e});return loading}
  function draw(){if(!index)return;const query=norm(input.value).trim();results.replaceChildren();if(!query){status.textContent='输入关键词，搜索标题、摘要和正文。';return}
    const terms=query.split(/\s+/).filter(Boolean);const ranked=index.map(x=>{const title=norm(x.title), desc=norm(x.description+' '+x.tags.join(' ')+' '+x.category), text=norm(x.text);let score=0;for(const t of terms){if(title.includes(t))score+=12;else if(desc.includes(t))score+=5;else if(text.includes(t))score+=1;else return null}return {x,score}}).filter(Boolean).sort((a,b)=>b.score-a.score||a.x.title.localeCompare(b.x.title,'zh-CN'));
    status.textContent=ranked.length?`找到 ${ranked.length} 条结果`:'没有匹配结果，试试其他关键词。';
    for(const {x} of ranked.slice(0,35)){const a=document.createElement('a');a.className='search-result';a.href=x.path;const strong=document.createElement('strong');strong.textContent=x.title;const small=document.createElement('small');small.textContent=x.type+' · '+x.category+' · '+x.description;a.append(strong,small);results.append(a)}
  }
  async function open(){if(dialog.open)return;trigger=document.activeElement;dialog.showModal();input.focus();status.textContent='正在加载搜索索引…';try{await ensure();draw()}catch{status.textContent='搜索加载失败，请关闭后重试。'}}
  document.querySelector('.search-trigger')?.addEventListener('click',open);document.querySelector('#close-search')?.addEventListener('click',()=>dialog.close());input?.addEventListener('input',draw);dialog?.addEventListener('close',()=>trigger?.focus());dialog?.addEventListener('click',e=>{if(e.target===dialog)dialog.close()});document.addEventListener('keydown',e=>{if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'){e.preventDefault();open()}if(e.key==='Enter'&&dialog.open&&document.activeElement===input)results.querySelector('a')?.click()});
})();
