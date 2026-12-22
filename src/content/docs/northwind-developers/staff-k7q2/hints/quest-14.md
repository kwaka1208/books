---
title: "Quest 14 のヒントカード（第8回：Pull Request を書く）"
pagefind: false
sidebar: {"label": "14 The Proposal"}
---

答えは書かず、「どこを読めばよいか」だけを日本語で渡します（英文の資料の見出しや用語は英語のまま）。使っても点は減りません。

| カード | 文面 |
| --- | --- |
| ステージ 1 | あなたの変更はバグを直すものです。README の type の表を見ましょう。subject は "round" のような動詞で始めます。 |
| ステージ 2 | `change.diff` の中で `diff --git` で始まる行を全部探しましょう。ファイル1つごとに、Changes に1行必要です。`issue-52.md` の Issue の番号は？ |
| ステージ 3 | 変えるのは `team/YOUR-ID.md` の1つだけです。`git add` にファイルの名前を書きましたか？ `Closes #` には、自分で立てた Issue の番号を書きます。 |
