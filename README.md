# room-search

一宮の部屋探しで、毎朝LINEに送る「今日のおすすめ3件」のまとめページです（GitHub Pages）。

- 1日分は `d/YYYYMMDD/`（`index.html`・`og.jpg`・`card.jpg`・`data.json`）
- ページは `python3 tools/make_page.py d/YYYYMMDD/data.json` で作る
- LINEにはページのURLを送り、`og.jpg` がリンクカードとして表示される
- 載せるのはSUUMOに公開されている物件情報だけ（個人情報は載せない）
