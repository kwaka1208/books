---
title: "Quest 21: The Postmortem Room の解説"
pagefind: false
sidebar: {"label": "21 The Postmortem Room"}
---


## このクエストで身につけたこと


障害のふりかえり（ポストモーテム）と、設計判断の記事（devlog）を読みました。


## ステージごとの解説

- ステージ 1（pickup）：Timeline には、最初に「データベースが落ちた」と思って再起動したことも書いてあります。<br>でも Root cause には「The database was not the cause」。本当の原因は、本番の設定が古い名前 pickup のままだったことでした。<br>Quest 20 であなたが CHANGELOG に BREAKING と書いた、あの名前の変更です。最初の推測と本当の原因を区別して読みましょう。
- ステージ 2（alert）：Action items の Owner が TBD（未定）のものは、昼に注文が10分ないときに alert を送る仕組みでした。
- ステージ 3（ledger）：記事の結論は「cents as int（セントの整数）」。receipt.py の 1.1 と 2.2 を 110 と 220 に直すと、合計は正確に 330 になります。<br>float は丸め誤差が出るので不採用。Decimal も不採用でしたが、理由は「全員が使い続ける必要がある・遅い」でした。<br>「何を選んだか」だけでなく「なぜ他を選ばなかったか」を読むのが、技術記事を読むコツです。

## 覚えておきたい言葉


blameless（人を責めない） / root cause（根本原因） / impact（影響） / action item（再発防止の作業）


owner / TBD（未定） / TL;DR（要約） / trade-off（どちらかを取ると、どちらかを失う）


## 実際の開発では


障害は誰にでも起きます。大事なのは、ふりかえりを書いて、同じことを二度と起こさないことです。


第15回の発表では、あなたも15回のふりかえりを話します。
