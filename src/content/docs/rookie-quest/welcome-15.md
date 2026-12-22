---
title: "第15回 届いた Issue に答える"
description: "自分のクエストに届いた Issue にお礼と直し方をコメントし、README を直すプルリクエストを出します。最後に、15回でできるようになったことを発表します。"
sidebar:
  order: 315
---

| 回 | ジャンル | 種類 | 現場のフォルダ |
| --- | --- | --- | --- |
| 第15回 | 振り返り | 書く | `welcome/` |

## 物語

あなたが作ったクエストを、班の人が遊んでくれた。どこで迷ったかが、Issue で届いている。

今度は、届いた声に答える番だ。

## 届いた Issue に答える

1. 元の現場の Issue で、`welcome` のラベルの中から、自分のフォルダについての Issue を探します。
   Issue の一覧にはフラグの提出なども並んでいるので、検索欄に次のように書いて絞り込みます。

       is:issue label:welcome

2. まず、Issue にお礼と、どう直すかを英語でコメントします。
3. README を直し、プルリクエストを出します。説明文には `Closes #N` を書きます（`N` は Issue の番号）。

       git switch main
       git pull
       git switch -c welcome-fix
       （README を直す）
       git add welcome/YOUR-ID
       git commit -m "docs: make the usage of my welcome quest clearer"
       git push -u origin welcome-fix

## 発表する

最後に、15回でできるようになったことを発表します。

初日の朝、受付の貼り紙の前で固まっていたことを思い出してみましょう。README を読む側から、書く側、案内する側へ。何ができるようになったでしょうか。
