from base64 import b64encode
from pathlib import Path
from html import escape
def bi(en,ja):
    return f'<span class="en" lang="en">{escape(en)}</span><span class="ja" lang="ja">{escape(ja)}</span>'
def pic(file,alt):
    kind='png' if file.endswith('png') else 'jpeg'
    data=b64encode((Path(__file__).parent/'assets'/file).read_bytes()).decode()
    return f'<img src="data:image/{kind};base64,{data}" alt="{alt}">'
def figure(file,alt,en,ja):
    key=file.split('.')[0]
    return f'<figure><input type="checkbox" aria-label="Zoom / 拡大 {key}" id="zoom-{key}"><label for="zoom-{key}">{pic(file,alt)}</label><figcaption>{bi(en,ja)} · {bi("Click to zoom","クリックで拡大")}</figcaption></figure>'
def block(en,ja,text,jtext):
    return '<h2>'+bi(en,ja)+'</h2><p>'+bi(text,jtext)+'</p>'
n=bi('Rakuraku Notion','らくらくNotion')
w=bi('Water in interactive media art','「水」と体験型メディアアート')
def showcase():
    waves=''.join(f'<ellipse cx="354" cy="119" rx="{i*11}" ry="{i*5}" fill="none" stroke="#c5e6e3" stroke-width=".85" transform="rotate(-17 354 119)"/>' for i in range(1,39))
    water=f'<svg viewBox="0 0 480 270" aria-hidden="true">{waves}<text x="36" y="66" font-size="16" letter-spacing="4">MADB</text><text x="31" y="148" font-size="67" font-family="Georgia,serif">Water</text><text x="36" y="222" font-size="15">Media art   /   2024</text></svg>'
    return f"""<div id="works" class="show" tabindex="-1"><h2>{bi('Selected work','制作・分析作品')}</h2><div class="tiles">
<a href="#notion"><div>{pic('notion.jpg','らくらくNotion')}</div><strong>{n}</strong><small>{bi("Chrome extension","Chrome拡張")}</small><span aria-hidden="true">→</span></a>
<a href="#water"><div>{water}</div><strong>{w}</strong><small>{bi("Digital humanities","デジタル人文学")}</small><span aria-hidden="true">→</span></a>
</div></div>"""
def stories():
    back='<a class="back" href="#works">← '+bi('Selected work','作品一覧へ')+'</a>'
    a=['<main id="notion" class="story">',back,'<small>01　/　enPiT　·　Chrome extension　·　2025–26</small>',f'<h1>{n}</h1>',
    '<p class="lead">'+bi('A Chrome extension that lets visual creators save a reference, note what caught their eye and find it again in Notion.','映像や画像の制作者が、気になった資料を、気になった理由と一緒にNotionに残せるChrome拡張です。')+'</p>',
    '<div class="award">'+bi('Excellence Award · University of Tsukuba enPiT · Team of six','筑波大学 enPiT 学内優秀賞　／　6人でのチーム開発')+'</div>',
    block('Why a browser extension?','なぜブラウザ拡張にしたのか','We started with a standalone library for creative references. During reviews, we heard from people who had tried Notion but given up on configuring it. We shifted our focus to the moment they find something worth saving.','最初は独自の資料管理ツールを作っていました。レビューで「Notionを試したけれど、設定が難しくて挫折した」という声を聞き、資料を見つけたその場で、迷わず保存できる仕組みに方向を転換しました。'),
    figure('save.png','Save panel with tags and notes','Choose a destination, add a tag and jot down a note without leaving the page.','ページを開いたまま保存先を選び、タグやメモを追加。'),
    figure('gallery.jpg','Notion gallery of video references','Compare saved videos and images side by side in the Notion gallery.','保存した動画や画像をNotionのギャラリーで見比べる。'),
    block('My role','私の担当','I helped plan and lead product reviews, gathered feedback in person and reviewed code. We acted out a creator’s workflow and left time for participants to try the extension and tell us where they got stuck.','PM班でレビューの準備と説明、聞き取り、コードレビューを担当しました。資料を集める場面をチームで寸劇にし、説明を短くして、デモを見た参加者から使いづらい点を直接聞く時間を確保しました。'),
    '<div class="end">'+back+'<a href="#water">'+w+' →</a></div></main>',
    '<main id="water" class="story">',back,'<small>02　/　MADB　·　SPARQL　·　Python　·　MeCab　·　2024</small>',f'<h1>{w}</h1>',
    '<p class="lead">'+bi('What do visitors experience when artists work with water? I searched Japan’s Media Arts Database for clues in exhibition titles and descriptions.','水を使った作品で、来場者は何を体験するのか。自分でもいつか水をテーマにした展示を作りたいと思い、メディア芸術データベース（MADB）で過去の催事や展示の記録を調べました。')+'</p>',
    '<div class="award">'+bi('First place in the class competition · Course grade 100/100','文化学データ演習Ⅱ　／　授業内コンペ1位　／　授業評点 100点')+'</div>',
    block('From archive records to nouns','展示の記録から名詞を取り出す','My SPARQL query returned 63 records matching terms related to both water and experience. I used MeCab to extract Japanese nouns and counted their occurrences in Python.','SPARQLで「水」と「体験」の両方に関連する語句を含む記録を検索すると、63件が該当しました。MeCabで文章を分割し、名詞だけを取り出してPythonで出現回数を数えました。'),
    figure('code.png','Python and MeCab','The noun extraction function from my notebook.','分析に使ったノートブックから、名詞を抽出する関数。'),
    '<div class="chart"><b>'+bi('Selected nouns · number of mentions','主な名詞の出現回数')+'</b>']
    for en,ja,v in [('Video','映像',83),('Sound','音',63),('Smell','匂い',29)]:
        a.append(f'<div>{bi(en,ja)}<i style="width:{100*v/83:.2f}%"></i><b>{v}</b></div>')
    a+=['</div>',block('29 mentions, just two works','「匂い」は29回。でも、作品は2つ。','At first I wondered if scent was a trend. Reading the records showed that just two works accounted for all 29 mentions. Even the character for water, 水, sometimes came from the word Wednesday, 水曜日. I had to check what each word meant in context.','「匂い」が上位に入り、嗅覚を使う作品が流行していたのかと考えました。ところが元の記録を読むと、29回の出現はわずか2作品に集中していました。「水」も、開催日の「水曜日」に含まれるだけの例があります。単語の頻度から作品の傾向を読み取るには、一件ずつ文脈を確かめる必要がありました。'),
    figure('results.png','Report excerpt, section 4.9','From the original report, section 4.9.','提出レポートの4.9節より抜粋。'),
    '<div class="end">'+back+'<a href="#notion">'+n+' →</a></div></main>']
    return ''.join(a)
