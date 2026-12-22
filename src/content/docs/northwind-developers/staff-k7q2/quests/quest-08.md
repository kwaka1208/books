---
title: "Quest 8: The Bug Report"
pagefind: false
sidebar: {"label": "08 The Bug Report"}
---

- 回：第5回（Issue）
- 種類：書くクエスト・2ステージ
- 原本：[quests/quest-08/](https://github.com/kwaka1208/quests-template/tree/main/quest-08)

サポートデスクに届いた報告は、本文が "It doesn't work." の1行だけ。何が起きたのか見えなければ、直しようがない。

## このクエストで経験できること

- バグ報告の4つの要素（再現手順・期待した動き・実際の動き・環境）を英語で書く
- ツールをいろいろな入力で試して、エラーで止まる入力を自分で見つける
- 何が起きるかがわかるタイトル、番号つきの手順、エラーの最後の行、Python の版と OS をそろえる
- 書いた手順で本当にバグが再現できるかを確かめる（チェッカーが手順のコマンドを実際に動かす）

前のクエスト（Quest 7）で読んだ Issue を、今度は書く側に回ります。

## 進め方

1. `python tip.py 50 2` などで、チップの割り勘ツールを試す。数をいろいろ変えて、Traceback が出て止まる入力を探す
2. ステージ1：`issue.md` の4つの部分を埋める。`python check.py --stage 1` → `python quest.py --stage 1`
3. ステージ2：タイトル（4〜10語くらい）、2つ以上の番号つき手順（コマンドはバッククォートで囲む）、Actual にエラーの最後の行、Environment に Python の版と OS を書き、再現しやすい報告にする。`python check.py --stage 2` → `python quest.py --stage 2`
4. フラグを現場の Issue（**Submit a Flag**）で提出する

## 参照するサイトとドキュメント

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-08/README.md)：「バグ報告の4つの部分」
- [issue.md](https://github.com/kwaka1208/quests-template/blob/main/quest-08/issue.md)：書くバグ報告
- [tip.py](https://github.com/kwaka1208/quests-template/blob/main/quest-08/tip.py)：バグのあるツール

外のサイト：なし
