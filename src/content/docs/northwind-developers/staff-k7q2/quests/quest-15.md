---
title: "Quest 15: Sprint Review I"
pagefind: false
sidebar: {"label": "15 Sprint Review I"}
---

- 回：第9回（中間のまとめ）
- 種類：読むクエスト・3ステージ（教室では時間を区切る）
- 原本：[quests/quest-15/](https://github.com/kwaka1208/quests-template/tree/main/quest-15)

v2.0 ベータ版の公開前夜。サーバーが起動しない、メニューが同期しない、「値段がおかしい」という問い合わせまで、全部が同時に来た。残り1時間。

## このクエストで経験できること

- 第2〜8回で読んだもの（エラーメッセージ、help、ドキュメント、Q&A、Issue、コードコメント、Pull Request）を組み合わせて、実際のトラブルを片づける
- どの文書を読めばよいかを、自分で選ぶ（README の「思い出そう」の表が、どのクエストを思い出せばよいかを示す）
- 時間を区切って取り組む（制限時間は教員が伝える。エンジンにタイマーはない）

## 進め方

1. ステージ1：`beta.py` でベータ版のサーバーを起動する。help とエラーを読み、設定（`beta.json`・`staging.json`）の壊れているところを直す。合言葉を答える
2. ステージ2：動かなくなった `menu_sync.py` を、`kitchen` のドキュメント（版に注意）かフォーラムを参考に直して実行する。今日のメニューで0セントの品物を答える
3. ステージ3：`issues/` の中の open のバグを読み、マージ済みの PR（`pr-61.md`・`pr-61.diff`）も見ながら `prices.py` を直す。`python total.py` を実行し、合言葉を答える
4. フラグを現場の Issue（**Submit a Flag**）で提出する

`beta.py`・`kitchen/`・`total.py` は編集しません。

## 参照するサイトとドキュメント

外のサイト

- Northwind Developers の `kitchen` のドキュメント：https://books.crssrds.jp/northwind-developers/docs/kitchen/ （ステージ2。中身は `docs/` と同じ）
- Northwind Answers：https://books.crssrds.jp/northwind-developers/answers/ （ステージ2。このクエストの質問は https://books.crssrds.jp/northwind-developers/answers/q-3001/ ）

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-15/README.md)：ファイルの一覧と「思い出そう」の表
- [beta.py](https://github.com/kwaka1208/quests-template/blob/main/quest-15/beta.py)、[beta.json](https://github.com/kwaka1208/quests-template/blob/main/quest-15/beta.json)、[staging.json](https://github.com/kwaka1208/quests-template/blob/main/quest-15/staging.json)：サーバーと設定（ステージ1）
- [menu_sync.py](https://github.com/kwaka1208/quests-template/blob/main/quest-15/menu_sync.py)、[docs/index.md](https://github.com/kwaka1208/quests-template/blob/main/quest-15/docs/index.md)（[v2](https://github.com/kwaka1208/quests-template/blob/main/quest-15/docs/v2/api.md)・[v3](https://github.com/kwaka1208/quests-template/blob/main/quest-15/docs/v3/api.md)）、[forum/q-3001.md](https://github.com/kwaka1208/quests-template/blob/main/quest-15/forum/q-3001.md)：メニューの同期（ステージ2）
- [issues/](https://github.com/kwaka1208/quests-template/tree/main/quest-15/issues)（Issue が3つ）、[pr-61.md](https://github.com/kwaka1208/quests-template/blob/main/quest-15/pr-61.md)、[pr-61.diff](https://github.com/kwaka1208/quests-template/blob/main/quest-15/pr-61.diff)、[prices.py](https://github.com/kwaka1208/quests-template/blob/main/quest-15/prices.py)、[total.py](https://github.com/kwaka1208/quests-template/blob/main/quest-15/total.py)：値段（ステージ3）
