---
title: "Quest 18: The Reviewer"
pagefind: false
sidebar: {"label": "18 The Reviewer"}
---

- 回：第10回（コードレビュー）
- 種類：書くクエスト・3ステージ（ステージ3は現場で本物のレビューを付ける）
- 原本：[quests/quest-18/](https://github.com/kwaka1208/quests-template/tree/main/quest-18)

Daiki が Pull Request #66（キッチンの在庫を管理する機能）を出し、レビュー担当の欄に自分の名前がある。初レビュー。そして最後に、班の人が現場に出した本物の PR をレビューする。

## このクエストで経験できること

- コードレビューを英語で書く。行番号とラベル（`blocking:`・`nit:`・`question:`・`optional:`）を付ける
- 相手ではなくコードについて、ていねいに書く
- PR の説明文とコードの動きを照らし合わせ、本当のバグだけを `blocking` にし、レビューの結論（Approve／Comment／Request changes）をそろえる
- GitHub の **Files changed** で、行にコメントを付けて本物のレビューを出す

前のクエスト（Quest 17）で読んだコードレビューを、今度は書く側に回ります。

## 進め方

1. `pr-66.md` を読み、`python try_stock.py` でコードを試す
2. ステージ1：`review.md` に、判断と3つ以上のコメント（`?` つきの質問を1つ）を書く。`python check.py --stage 1` → `python quest.py --stage 1`
3. ステージ2：説明文の "You can take all the items, down to zero." が本当か `try_stock.py` で確かめ、バグのある行に `blocking:` をつけて、判断も見直す。`python check.py --stage 2` → `python quest.py --stage 2`
4. ステージ3（現場の GitHub で行う）
   1. 教員が示す組み合わせの表で、レビューする PR の番号を確かめる（Quest 14 ステージ3 で班の人が出したチームのページの PR。自分の PR はレビューできない）
   2. 元の現場の **Pull requests** でその PR を開き、**Files changed** で行の横の **+** から、ラベルつきのコメントを2つ以上書く（本名や学校・会社の名前があれば `blocking:`）
   3. **Review changes** で Approve・Comment・Request changes のどれかを選んで **Submit review**
   4. `python check.py --stage 3 NUMBER`（NUMBER はレビューした PR の番号）→ `python quest.py --stage 3`
5. フラグを現場の Issue（**Submit a Flag**）で提出する

自分の PR にレビューが届いたら、`team-page` のブランチで直して push します（README の手順）。レビューが終わった PR は、教員が本名などがないか確かめてからマージします。相手がいない学習者には、教員がまだレビューの付いていない PR を割り当てます。

## 参照するサイトとドキュメント

GitHub のページ

- 元の現場の **Pull requests** のタブ（`https://github.com/kwaka1208/<現場のリポジトリ>/pulls`）と、各 PR の **Files changed**

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-18/README.md)：「review.md の書き方」「優しく、わかりやすいコメントを書く」「ステージ3」の手順
- [pr-66.md](https://github.com/kwaka1208/quests-template/blob/main/quest-18/pr-66.md)：Pull Request #66 の説明文
- [stock.py](https://github.com/kwaka1208/quests-template/blob/main/quest-18/stock.py)・[try_stock.py](https://github.com/kwaka1208/quests-template/blob/main/quest-18/try_stock.py)：PR のコードと、試すスクリプト
- [review.md](https://github.com/kwaka1208/quests-template/blob/main/quest-18/review.md)：書くレビュー
