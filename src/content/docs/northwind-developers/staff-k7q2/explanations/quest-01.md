---
title: "Quest 1: The Broken Build の解説"
pagefind: false
sidebar: {"label": "01 The Broken Build"}
---


## このクエストで身につけたこと


エラーメッセージ（Traceback）は「下から」読みます。いちばん下の行に、エラーの種類と理由があります。


## ステージごとの解説

- ステージ 1（version）：最後の行は KeyError: 'version'。辞書（ここでは settings.json）に「version」というキーがない、という意味です。
- ステージ 2（8）：JSON のエラーは「line 9」を指していましたが、本当の間違いは 8 行目の「]」の後のカンマ抜けです。<br>Python は「次に , があるはずなのに、ない」と気づいた場所を教えます。原因はその直前にあることが多いのです。
- ステージ 3（teamwork）：git のマージ衝突。git status の案内文（both modified、use "git add" ...）を読めば、次にすることがわかります。<br>両方の変更が正しいときは、両方を残して印（<<<<<<< ======= >>>>>>>）を消し、add して commit します。

## 覚えておきたい言葉


most recent call last（最後の呼び出しが一番下） / Expecting ',' delimiter（, があるはず）


Unmerged paths（マージが終わっていないファイル） / both modified（両方が変更した）


## 実際の開発では


エラーを見たら、まず最後の行を声に出して読みましょう。たいていの答えはそこにあります。
