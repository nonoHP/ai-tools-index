# 世の中の道具索引（サイト）

`~/ai-config/資料庫/世の中の道具/` の索引を、検索して見るためのページ（GitHub Pages）。

- 作り直し：`python build.py`（data.json を作り直す）→ commit・push
- 画面：index.html（Linear 風。DESIGN.md）
- 元データの集め方：`python ~/ai-config/資料庫/世の中の道具/集める.py all`
- 画面（2026-12-15）：「道具」タブは左に絞り込み（ランク・種類・対象・分野。件数つき）、右に2列の一覧。左の一覧は隠したプルダウンの選択肢から作る（`renderSide`）。ランクCは `data_c.json` を、Cを出すときだけ読む。
