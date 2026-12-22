---
title: "Quest 24: The Spec Writer の解説"
pagefind: false
sidebar: {"label": "24 The Spec Writer"}
---


## このクエストで身につけたこと


チームの決めごとを、だれが読んでも同じ意味になる仕様書にしました。


## ステージごとの解説

- ステージ 1（charter）：1つのルールに、大文字のキーワードを1つ。小文字の must は「ふつうの英語」なので、強さが伝わりません。<br>1文に MUST と MUST NOT が入るなら、2つのルールに分けます。
- ステージ 2（cornerstone）：メモの言葉から、キーワードを選びました。<br>「never（決して）」→ MUST NOT、「if you want（よければ）」→ MAY、「it is better to（〜のほうがよい）」→ SHOULD。<br>100件を MUST にすると、古い履歴を持つファイルがすべて「違反」になってしまいます。言葉の強さは、そのまま決まりの強さです。

## 3か月をふりかえって


最初のクエストで、あなたは README の見出しを読んで社内 Wi-Fi の合言葉を探しました。


いまは、ほかの人が読む仕様書を書いています。読む側から、書く側、決める側へ。ここまで本当によくがんばりました。


## 覚えておきたい言葉


MUST / MUST NOT / SHOULD / MAY / as described in RFC 2119


It is better to ...（〜するほうがよい） / never（決して〜ない） / if you want（よければ）


## 実際の開発では


次の回からは、来月入ってくる新人のために、小さなクエストを英語で作ります。班の人が README だけで解き、届いた Issue に答えます。


Misaki からのひとこと：「来月、新しい人が入ってくる。今度はあなたが案内する番だよ」
