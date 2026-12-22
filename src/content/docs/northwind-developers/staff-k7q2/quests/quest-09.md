---
title: "Quest 9: The Help Forum"
pagefind: false
sidebar: {"label": "09 The Help Forum"}
---

- 回：第6回（Q&A サイト）
- 種類：読むクエスト・3ステージ
- 原本：[quests/quest-09/](https://github.com/kwaka1208/quests-template/tree/main/quest-09)

Yui の画面には、いつもチームの Q&A フォーラム **Northwind Answers** が開いている。「めちゃくちゃ助かるよ。でも、うのみは危険」。

## このクエストで経験できること

- Q&A サイト（Stack Overflow と同じしくみ）の質問・回答・コメント・得点の読み方を知る
- 採用された回答が古いこと、得点の高い回答が間違っていてコメントで訂正されていることを経験し、回答を読み比べる
- エラーメッセージの、エラーの種類で始まる行で検索する（ファイル名や行番号は外す）
- duplicate で閉じられた質問から、元の質問をたどる

## 進め方

1. Northwind Answers を Web サイトで開く（または `forum/index.md` から読む）
2. ステージ1：`forum/q-1042.md` を参考に、`mapping.py` の `is_mapping()` を書いて `python mapping.py` を実行する。表示された単語を答える
3. ステージ2：`python export.py` がエラーで止まる。そのエラーでフォーラムを検索し、duplicate をたどって `export.py` を直し、もう一度実行する
4. ステージ3：`forum/q-1500.md` を参考に、`tickets.py` の `clean()` を書いて `python tickets.py` を実行する
5. フラグを現場の Issue（**Submit a Flag**）で提出する

どのスクリプトも、編集してよいのは `Do not edit below this line` の行より上だけです。

## 参照するサイトとドキュメント

外のサイト

- Northwind Answers（Q&A フォーラム）：https://books.crssrds.jp/northwind-developers/answers/ （中身は `forum/` と同じ。上の検索窓で検索できる）
- Python の `json.dumps` のドキュメント：https://docs.python.org/3/library/json.html#json.dumps （フォーラムの回答の中からリンク）

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-09/README.md)：「フォーラムの開き方」「Q&A のページの読み方」「エラーメッセージで検索するには」
- [forum/index.md](https://github.com/kwaka1208/quests-template/blob/main/quest-09/forum/index.md)：フォーラムの質問の一覧（7件）
- [mapping.py](https://github.com/kwaka1208/quests-template/blob/main/quest-09/mapping.py)・[export.py](https://github.com/kwaka1208/quests-template/blob/main/quest-09/export.py)・[tickets.py](https://github.com/kwaka1208/quests-template/blob/main/quest-09/tickets.py)：直すスクリプト
