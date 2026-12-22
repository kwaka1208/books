---
title: "Quest 8: The Bug Report の解説"
pagefind: false
sidebar: {"label": "08 The Bug Report"}
---


## このクエストで身につけたこと


読んだ人がすぐにバグを再現できる、バグ報告の書き方を覚えました。


## ステージごとの解説

- ステージ 1（label）：タイトルと4つの見出し（Steps to reproduce / Expected / Actual / Environment）を埋めました。
- ステージ 2（repro）：手順は番号付きで、コマンドはそのまま実行できる形に。チェッカーは本当にコマンドを実行して確かめました。<br>Actual には、本物のエラーの最後の行をコピーします。Python の版で言い回しが少し違うので、思い出して書くのは危険です。

## 覚えておきたい言葉


Steps to reproduce（再現手順） / Expected（期待した結果） / Actual（実際の結果）


Environment（環境） / Crash when ...（〜のときに落ちる）


## 実際の開発では


「動きません」だけの報告は、直す人の時間を一番使わせます。1分で再現できる報告を書きましょう。
