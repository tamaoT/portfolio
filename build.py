from works import showcase,stories
from base64 import b64encode
import json, calendar, re
from pathlib import Path
from html import escape as esc
from itertools import groupby
base=Path(__file__).resolve().parent
def load(name):return json.loads((base/'data'/(name+'.json')).read_text(encoding='utf8'))
p=load('profile')
rows=sorted(load('records'), key=lambda r:r['date'], reverse=True)
cats={'research':('Research','研究経験'),'outreach':('Education & gender equity','教育・ジェンダー'),'talks':('Presentations','学会発表'),'honors':('Honors & awards','受賞・採択'),'projects':('Projects','開発プロジェクト'),'education':('Education','学歴')}
seen=set()
for r in rows:
    assert r['category'] in cats
    for d in [r['date'],r['end']]:
        if d not in ('','now'):assert re.fullmatch(r'\d{4}(-(0[1-9]|1[012]))?',d)
    assert r['date'] and r['date']!='now' and (not r['end'] or r['end']>=r['date'])
    for l in ['en','ja']:
        assert len(r[l])==2 and all(r[l])
        if 'news' in r:assert r['news'][l]
    if 'url' in r:assert r['url'].startswith('https://')
    key=(r['date'],r['en'][0])
    assert key not in seen
    seen.add(key)
def portrait(name):
    path=p.get('photo')
    if not path:
        return '<div class="portrait" aria-hidden="true"><span>TT</span></div>'
    image=(base/path).resolve()
    assert image.is_relative_to(base)
    mime={'.jpg':'jpeg','.jpeg':'jpeg','.png':'png','.webp':'webp'}[image.suffix.lower()]
    raw=b64encode(image.read_bytes()).decode()
    return f'<div class="portrait"><img src="data:image/{mime};base64,{raw}" alt="{name}"></div>'

def page(timeline=False):
    out=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Tamao Takahashi · 高橋 玉緒</title><script defer src="./records.js"></script><style>',(base/'style.css').read_text(encoding='utf8'),'</style><body id="top">']
    for i,name in enumerate(['en','ja','topics','time']):
        tick=' checked' if i in (0,2+int(timeline)) else ''
        group='lang' if i<2 else 'layout'
        label=['English','日本語','By topic / 分野別','Timeline / 時系列'][i]
        out.append(f'<input type="radio" name="{group}" id="{name}" aria-label="{label}"{tick}>')
    out.append('<header><a class="brand" href="#top">TT<b>.</b></a><div class="lang"><label for="en">English</label><i>/</i><label lang="ja" for="ja">日本語</label></div></header>')
    out.append(stories())
    for j,l in enumerate(['en','ja']):
        def tr(en,ja):return ja if j else en
        def date(d):
            if d=='now':return tr('Present','現在')
            if len(d)==4:return d
            y,m=map(int,d.split('-'))
            return tr(f'{calendar.month_abbr[m]} {y}',f'{y}年{m}月')
        name,sub,bio,interest=map(esc,p[l])
        links=''.join(f'<a href="{esc(v)}">{esc(k)}</a>' for k,v in p['links'].items() if v.startswith(('https://','mailto:')))
        tag=f'class="hero {l}" lang="{l}"'
        out.append(f'<div {tag}>{portrait(name)}<div class="identity"><h1>{name}</h1><div class="sub">{sub}</div><div class="links">{links}</div></div><div class="bio"><p>{bio}</p><p>{interest}</p></div></div>')
        out.append(f'<div class="bar {l}" lang="{l}"><div class="switch"><label for="topics">{tr("By topic","分野別")}</label><label for="time">{tr("Timeline","時系列")}</label></div></div>')
        def entry(r,mode):
            title,detail=map(esc,r['honor'][l] if mode=='honors' and 'honor' in r else r[l])
            if 'url' in r:title=f'<a href="{esc(r["url"])}">{title}</a>'
            when=esc(r['period'][l]) if 'period' in r else date(r['date'])
            if r['end'] and mode!='news':when+=tr(' – ','〜')+date(r['end'])
            kind=f'<span class="kind">{cats[r["category"]][j]}</span>' if mode=='time' else ''
            body=esc(r['news'][l]) if mode=='news' else f'<h3>{title}</h3><p>{detail}</p>'
            if r.get("work"):
                body+=f'<a class="view" href="#{r["work"]}">{tr("View project","作品を見る")} →</a>'
            return f'<article><div><time datetime="{r["date"]}">{when}</time>{kind}</div><div>{body}</div></article>'
        out.append(f'<div class="topics {l}" lang="{l}">')
        for k in ['news',*cats]:
            data=[r for r in rows if 'news' in r][:5] if k=='news' else [r for r in rows if r['category']==k or (k=='honors' and 'honor' in r)]
            if not data:continue
            heading=tr('News','近況') if k=='news' else cats[k][j]
            out.append(f'<section id="{l}-{k}" class="{k}"><h2>{heading}</h2><div>')
            out.extend(entry(r,k) for r in data)
            out.append('</div></section>')
        out.append(f'</div><div class="timeline {l}" lang="{l}">')
        for year,events in groupby(rows,lambda r:r['date'][:4]):
            out.append(f'<section id="{l}-y{year}"><h2 class="year">{year}</h2><div>')
            out.extend(entry(r,'time') for r in events)
            out.append('</div></section>')
        out.append('</div>')
    out.append(showcase())
    for l,link in [('en','Back to top'),('ja','トップへ')]:
        out.append(f'<footer class="{l}" lang="{l}">{esc(p[l][0])}<a href="#top">{link} ↑</a></footer>')
    out.append('</body></html>')
    return '\n'.join(out)
if __name__=='__main__':
    (base/'index.html').write_text(page(),encoding='utf8')
    print(len(rows),'records')
