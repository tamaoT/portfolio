// Refresh the static snapshot only when published records have changed.
function portfolioViews(input) {
  const labels = {
    news:['News','近況'],research:['Research','研究経験'],
    outreach:['Education & gender equity','教育・ジェンダー'],
    talks:['Presentations','学会発表'],honors:['Honors & awards','受賞・採択'],
    projects:['Projects','開発プロジェクト'],education:['Education','学歴']
  };
  const languages = ['en','ja'];
  const valid = x => typeof x==='string' && x.trim().length;
  const dateOK = d => /^\d{4}(-(0[1-9]|1[0-2]))?$/.test(d);
  if (!Array.isArray(input) || !input.length) throw Error('Missing records');
  for (const r of input) {
    if (!Object.hasOwn(labels,r.category) || r.category==='news' || !dateOK(r.date)
        || (r.end && r.end!=='now' && (!dateOK(r.end) || r.end<r.date))
        || (r.url && !/^https:\/\//.test(r.url))
        || (r.work && !['water','notion'].includes(r.work))) throw Error('Invalid record');
    for (const l of languages){
      if (![r,...(r.honor?[r.honor]:[])].every(v=>Array.isArray(v[l])&&v[l].length===2&&v[l].every(valid))
          || (r.news && !valid(r.news[l])) || (r.period && !valid(r.period[l]))) throw Error('Incomplete translation');
    }
  }
  const records=[...input].sort((a,b)=>b.date.localeCompare(a.date));
  const esc=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'","&#x27;");
  const views={};
  languages.forEach((l,i)=>{
    function format(d){
      if(d==='now')return i?'現在':'Present';
      if(d.length===4)return d;
      const [y,m]=d.split('-');
      return i?y+'年'+Number(m)+'月':'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ')[Number(m)-1]+' '+y;
    }
    function entry(r,mode){
      const [title,detail]=(mode==='honors'&&r.honor?r.honor:r)[l].map(esc);
      const heading=r.url?'<a href="'+esc(r.url)+'">'+title+'</a>':title;
      let when=r.period?esc(r.period[l]):format(r.date);
      if(r.end&&mode!=='news')when+=(i?'〜':' – ')+format(r.end);
      const kind=mode==='time'?'<span class="kind">'+labels[r.category][i]+'</span>':'';
      let body=mode==='news'?esc(r.news[l]):'<h3>'+heading+'</h3><p>'+detail+'</p>';
      if(r.work)body+='<a class="view" href="#'+r.work+'">'+(i?'作品を見る':'View project')+' →</a>';
      return '<article><div><time datetime="'+r.date+'">'+when+'</time>'+kind+'</div><div>'+body+'</div></article>';
    }
    let topics='',timeline='';
    for(const k of Object.keys(labels)){
      const items=k==='news'?records.filter(r=>r.news).slice(0,5):records.filter(r=>r.category===k||(k==='honors'&&r.honor));
      if(items.length)topics+='<section id="'+l+'-'+k+'" class="'+k+'"><h2>'+esc(labels[k][i])+'</h2><div>'+items.map(r=>entry(r,k)).join('')+'</div></section>';
    }
    for(const year of new Set(records.map(r=>r.date.slice(0,4)))){
      timeline+='<section id="'+l+'-y'+year+'"><h2 class="year">'+year+'</h2><div>'+records.filter(r=>r.date.startsWith(year)).map(r=>entry(r,'time')).join('')+'</div></section>';
    }
    views['.topics.'+l]=topics;
    views['.timeline.'+l]=timeline;
  });
  return views;
}
if(typeof document!=='undefined' && /^https?:$/.test(location.protocol)){
  fetch('./data/records.json',{cache:'no-cache'}).then(response=>{
    if(!response.ok)throw Error('Unable to load records');
    return response.json();
  }).then(data=>{
    const views=portfolioViews(data);
    for(const [selector,html] of Object.entries(views)){
      const container=document.querySelector(selector);
      if(container.innerHTML!==html)container.innerHTML=html;
    }
  }).catch(err=>console.warn('Showing the static portfolio snapshot.',err));
}
if(typeof module!=='undefined')module.exports=portfolioViews;
