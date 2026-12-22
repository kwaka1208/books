---
title: "Quest 17: The Review Room の解説"
pagefind: false
sidebar: {"label": "17 The Review Room"}
---


## このクエストで身につけたこと


レビューのコメントの「重さ」を読み分けて、必要なものから直しました。


## ステージごとの解説

- ステージ 1（balance）：レビューには3種類あります。Approve（承認）、Comment（意見だけ）、Request changes（修正を求める）。<br>Daiki は「LGTM!」と書いていますが、種類は Comment なので承認ではありません。承認したのは Kaito です。<br>コメントの頭のラベルで重さがわかります。blocking（15行目。必ず直す）、question（18行目。返信で答える）、<br>optional と nit（10・19・23行目。任意）。
- ステージ 2（gavel）：refund_points() は、ポイントを「取り戻す」ので負の数を返すべきでした。<br>他の部分まで変えるとテストが落ちます。マージ前に必要なのは blocking だけです。
- ステージ 3（polish）：Kaito の nit は「1 points は変。1 のときは 1 point」。Feel free to merge without it（なくてもマージしてよい）<br>とあるとおり任意ですが、直せばコードはよくなります。時間があるときに対応するのが nit です。

## 覚えておきたい言葉


LGTM（Looks good to me） / nit / blocking / optional / question


Feel free to ...（よければ〜して） / Not a big deal.（大したことではない） / Just curious.（ちょっと気になっただけ）


## 実際の開発では


question のコメントには、コードを変えずに返信で答えます。nit を直したら「Done!」と一言返すと、気持ちよく進みます。
