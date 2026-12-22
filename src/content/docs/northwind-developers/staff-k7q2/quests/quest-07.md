---
title: "Quest 7: The Support Desk"
pagefind: false
sidebar: {"label": "07 The Support Desk"}
---

- 回：第5回（Issue）
- 種類：読むクエスト・3ステージ
- 原本：[quests/quest-07/](https://github.com/kwaka1208/quests-template/tree/main/quest-07)

配属先はサポートデスク。届いた問題は1つずつ Issue になる。コメントが200ついている Issue もあり、全部を読む人はいない。

## このクエストで経験できること

- 長い Issue のスレッドから、メンテナの発言をもとに結論（修正が入る版と、それまでの回避策）を見抜く
- 途中にある間違った提案に惑わされない
- ラベル（`bug` など）・状態（open／closed）・duplicate で Issue を絞り込む
- Issue の Steps to reproduce のとおりに操作して、バグを再現する
- 環境変数（`export NAME=value`）を設定して、ツールの動きを変える

## 進め方

1. ステージ1：`issue-214.md` のスレッドを読み、修正がリリースされる版を答える
2. ステージ2：スレッドにある workaround を使って `python notes.py save` を実行し、合言葉を答える
3. ステージ3：`issues/` の5つの Issue から、open で `bug` のラベルがあり、duplicate ではないものを1つ選ぶ。その Steps to reproduce のとおりに操作し、エラーに入っているコードを答える
4. フラグを現場の Issue（**Submit a Flag**）で提出する

`notes.py` は編集しません。

## 参照するサイトとドキュメント

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-07/README.md)：「Issue の読み方」「環境変数の設定のしかた」
- [issue-214.md](https://github.com/kwaka1208/quests-template/blob/main/quest-07/issue-214.md)：長い Issue のスレッド（ステージ1・2）
- [issues/](https://github.com/kwaka1208/quests-template/tree/main/quest-07/issues)：短い Issue が5つ（ステージ3）
- [notes.py](https://github.com/kwaka1208/quests-template/blob/main/quest-07/notes.py)：Issue で話題になっているツール

外のサイト：なし
