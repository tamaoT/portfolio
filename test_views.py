from build import page,rows
from lxml import html
for layout in (False,True):
    root=html.fromstring(page(layout))
    assert root.xpath('//input[@checked]/@id')==['en','time' if layout else 'topics']
    assert not root.xpath('//nav')
    ids=root.xpath('//@id')
    assert len(ids)==len(set(ids))
    assert all(a[1:] in ids for a in root.xpath('//a[starts-with(@href,"#")]/@href'))
    assert all(k in ids for k in root.xpath('//label/@for'))
    for lang in ['ja','en']:
        topics=root.xpath(f'//div[@class="topics {lang}"]')[0]
        timeline=root.xpath(f'//div[@class="timeline {lang}"]')[0]
        titles=lambda view:[k.text_content() for k in view.xpath('.//h3')]
        assert titles(timeline)==[r[lang][0] for r in rows]
        assert sorted(titles(topics))==sorted(titles(timeline)+[r['honor'][lang][0] for r in rows if 'honor' in r])
        assert len(topics.xpath('.//section[@class="news"]//article'))==min(5,sum('news' in r for r in rows))
print('Passed')
import base64
for key in ('water','notion'):
    assert root.get_element_by_id(key).tag=='main'
    assert len(root.xpath(f'//a[@href="#{key}"]'))>=6
assert len(root.xpath('//figure'))==4
for img in root.xpath('//img'):
    assert len(base64.b64decode(img.get('src').split(',')[1],validate=True))>10000
assert '202310594' not in root.text_content()
print('Portfolio passed')
from build import p
for initial in (True,False):
    doc=html.fromstring(page(initial))
    works=doc.get_element_by_id('works')
    assert len(works.xpath('preceding-sibling::div[starts-with(@class,"timeline ") or starts-with(@class,"topics ")]'))==4
    assert [e.tag for e in works.itersiblings()]==['footer','footer']
    assert works.xpath('.//a/@href')==['#notion','#water']
    assert len(doc.xpath('//main//a[@href="#works"]'))==4
    assert len(doc.xpath('//div[@class="portrait"]'))==2
old=p['photo']
try:
    p['photo']='assets/save.png'
    assert len(html.fromstring(page()).xpath('//div[@class="portrait"]/img[starts-with(@src,"data:image/png;base64,")]'))==2
finally:
    p['photo']=old
print('Footer placement, detail links and portrait replacement passed')
