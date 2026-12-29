from build import rows,page
from lxml import html
from copy import deepcopy
import json,subprocess
def render(data):
    proc=subprocess.run(['node','-e',"process.stdout.write(JSON.stringify(require('./records.js')(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(data),text=True,capture_output=True,check=True)
    return json.loads(proc.stdout)
doc=html.fromstring(page().replace("\n",""))
for selector,markup in render(rows).items():
    name=selector[1:].replace('.',' ')
    el=doc.xpath(f'//div[@class="{name}"]')[0]
    assert ''.join(html.tostring(x,encoding='unicode').strip() for x in el)==''.join(html.tostring(x,encoding='unicode') for x in html.fragments_fromstring(markup)),selector
extra=deepcopy(rows[0])
extra.update(date='2099-01',en=['<test>','Test'],ja=['テスト','詳細'],news={'en':'<test>','ja':'テスト'})
for key,v in render(rows+[extra]).items():
    assert ('&lt;test&gt;' if key.endswith('.en') else 'テスト') in v and '<test>' not in v
    if 'topics' in key:assert len(html.fromstring(v).xpath('//section[@class="news"]//article'))==5
del extra['ja']
try:render(rows+[extra])
except subprocess.CalledProcessError:pass
else:raise AssertionError()
print('Four live views match v7. Bilingual additions, escaping, news limit and missing translation checked.')
