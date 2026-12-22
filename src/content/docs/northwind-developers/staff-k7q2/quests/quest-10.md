---
title: "Quest 10: The Good Question"
pagefind: false
sidebar: {"label": "10 The Good Question"}
---

- 回：第6回（Q&A サイト）
- 種類：書くクエスト・2ステージ
- 原本：[quests/quest-10/](https://github.com/kwaka1208/quests-template/tree/main/quest-10)

3ドルのランチでも5ドルのランチでも、もらえるポイントは2。誰も理由がわからない。Yui は「フォーラムで聞いてみようよ。ただし、雑な質問はスルーされる」と言う。

## このクエストで経験できること

- Q&A サイトに出す質問を英語で書く
- 具体的な疑問文のタイトル（`?` で終わる。"help" や "urgent" は書かない）をつける
- それだけで問題が再現できる短いコード（10行以内）を用意する
- 実際の出力をそのまま貼り、何をしたいか・何を試したかを書く

前のクエスト（Quest 9）で読んだ Q&A を、今度は質問する側に回ります。

## 進め方

1. `python points.py` で、おかしな結果を見る
2. ステージ1：`question.md` にタイトルを書き、`TODO` をすべて置き換える。`python check.py --stage 1` → `python quest.py --stage 1`
3. ステージ2：答えやすい質問にする。チェッカーは空のフォルダで、質問に貼ったコード**だけ**を実行して、本当におかしな結果が出るかを確かめる。`python check.py --stage 2` → `python quest.py --stage 2`
4. フラグを現場の Issue（**Submit a Flag**）で提出する

## 参照するサイトとドキュメント

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-10/README.md)：「よい質問とは」「それだけで動く、短いコード」
- [question.md](https://github.com/kwaka1208/quests-template/blob/main/quest-10/question.md)：書く質問
- [points.py](https://github.com/kwaka1208/quests-template/blob/main/quest-10/points.py)：ランチのポイント（どこかおかしい）

外のサイト

- Northwind Answers：https://books.crssrds.jp/northwind-developers/answers/ （Quest 9 で読んだ質問が、書き方の見本になる）
