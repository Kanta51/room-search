#!/usr/bin/env python3
"""一宮の部屋探し：1日分のページを作る。

使い方:
  python3 tools/make_page.py d/20261219/data.json

data.json の形:
{
  "date": "20261219",           # フォルダ名（YYYYMMDD）
  "label": "12/19",             # 画面に出す日付
  "items": [
    {"name": "アルバローズ末広", "total": "7.8", "rent": "7.3万＋管理費0.5万",
     "layout": "1LDK・45㎡", "station": "観音寺駅 徒歩10分", "age": "築4年・RC",
     "tag": "LDK12畳・テラス付", "url": "https://suumo.jp/chintai/jnc_000111054564/"}
  ]
}
"dream": {items と同じ形の1件} を足すと、一覧の下に「👑夢の1件」として金色の枠で出る（なくてもよい）。
同じフォルダに og.jpg（1200x630・リンクカード用）と card.jpg（縦長の一覧）を置いておくこと。
d/<date>/index.html と、トップの index.html（最新日へのリンク）を書き出す。
"""
import html
import json
import os
import sys

BASE = "https://kanta51.github.io/room-search"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def esc(s):
    return html.escape(str(s), quote=True)


def main(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    date, label, items = data["date"], data["label"], data["items"]
    dream = data.get("dream")
    n = len(items)
    plus = "＋夢の1件" if dream else ""
    title = f"🏠 今日のおすすめ{n}件{plus}（{label}）"
    desc = " / ".join(f"{i['name']} {i['total']}万円" for i in items)
    if dream:
        desc += f" / 👑夢 {dream['name']} {dream['total']}万円"
    page_url = f"{BASE}/d/{date}/"
    nums = "①②③④⑤"

    def row(i, no, cls=""):
        return f"""<a class="item{cls}" href="{esc(i['url'])}">
  <div class="no">{no}</div>
  <div class="txt"><b>{esc(i['name'])}</b>
  <span class="yen">{esc(i['total'])}<small>万円/月</small></span>
  <span>{esc(i['layout'])}｜{esc(i['station'])}｜{esc(i['age'])}</span>
  <span class="tag">{esc(i['tag'])}</span></div>
  <div class="go">くわしく見る ›</div>
</a>"""

    rows = "\n".join(row(i, nums[k]) for k, i in enumerate(items))
    if dream:
        rows += "\n<h2>👑 夢の1件（お金が無限にあったら）</h2>\n" + row(dream, "👑", " dream")

    page = f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="robots" content="noindex">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{page_url}">
<meta property="og:image" content="{page_url}og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<style>
body{{margin:0;background:#f3efe8;font-family:-apple-system,"Hiragino Sans",sans-serif;color:#222}}
main{{max-width:720px;margin:0 auto;padding:12px}}
h1{{font-size:20px;margin:6px 4px 10px}}
img{{width:100%;border-radius:12px;display:block}}
.item{{display:flex;align-items:center;gap:10px;background:#fff;border-radius:12px;padding:10px 12px;margin:10px 0;color:inherit;text-decoration:none}}
h2{{font-size:16px;margin:18px 4px 0}}
.dream{{box-shadow:inset 0 0 0 3px #e3b341}}
.no{{font-size:26px;font-weight:900;color:#e0452b}}
.txt{{flex:1;display:flex;flex-direction:column;gap:2px;font-size:14px}}
.txt b{{font-size:16px}}
.yen{{font-size:24px;font-weight:900;color:#e0452b}}
.yen small{{font-size:13px}}
.tag{{align-self:flex-start;background:#fff2cc;border-radius:5px;padding:1px 6px;font-size:12px}}
.go{{font-size:13px;color:#2a6;white-space:nowrap}}
footer{{font-size:12px;color:#888;margin:14px 4px}}
</style></head>
<body><main>
<h1>{esc(title)}</h1>
<img src="card.jpg" alt="今日のおすすめ一覧">
{rows}
<footer>もとの条件：一宮市か岐阜駅周辺・RC・1LDK〜2LDK・管理費込み10万円以下・駅徒歩10分以内・築10年以内。足りない日は一部ゆるめています。夢の1件は、地域だけ同じで家賃などの制限なしです（かんちゃんAIが毎朝えらんでいます）</footer>
</main></body></html>
"""
    out_dir = os.path.join(ROOT, "d", date)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(page)

    top = f"""<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8">
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url=d/{date}/">
<title>一宮の部屋探し</title></head>
<body><a href="d/{date}/">最新（{esc(label)}）を見る</a></body></html>
"""
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(top)
    print(page_url)


if __name__ == "__main__":
    main(sys.argv[1])
