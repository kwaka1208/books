---
title: "Quest 24: The Spec Writer"
pagefind: false
sidebar: {"label": "24 The Spec Writer"}
---

- 回：第13回（仕様書）
- 種類：書くクエスト・2ステージ
- 原本：[quests/quest-24/](https://github.com/kwaka1208/quests-template/tree/main/quest-24)

最後のクエスト。3か月前は README を読むのがやっとだった。今日 Haruto が持ってきたのは、新しいポイントカードのファイルの会議のメモ。「言葉を決めるのは、今度はきみだ」。

## このクエストで経験できること

- 仕様書を英語で書く
- `## Keywords` の節で、RFC 2119 のキーワードを使うことを宣言する
- チームの決めごとを番号つきの決まりにし、どの決まりにもキーワード（MUST・MUST NOT・SHOULD・MAY）をちょうど1つ、大文字で入れて使い分ける
- 会議のメモで決まったことと、例のファイルに出てくる項目を、もれなく決まりにする
- 仕様書に例のファイル（JSON）を添える

前のクエスト（Quest 23）で読んだ仕様書を、今度は書く側に回ります。

## 進め方

1. `notes.md`（チームが決めたこと）と `examples/` の2つの例を読む
2. ステージ1：`SPEC.md` に、仕様書の名前、`## Keywords` の節、5つ以上の番号つきの決まりを書く。`python check.py --stage 1` → `python quest.py --stage 1`
3. ステージ2：`notes.md` で決まったことを全部、決まりにする（例にあるフィールドには、どれも決まりが必要）。`## Example` に `json` のコードブロックで例を1つ足す。`python check.py --stage 2` → `python quest.py --stage 2`
4. フラグを現場の Issue（**Submit a Flag**）で提出する

## 参照するサイトとドキュメント

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-24/README.md)：「仕様書の書き方」
- [notes.md](https://github.com/kwaka1208/quests-template/blob/main/quest-24/notes.md)：チームが決めたこと
- [examples/](https://github.com/kwaka1208/quests-template/tree/main/quest-24/examples)：例のファイル（`card-1.json`・`card-2.json`）
- [SPEC.md](https://github.com/kwaka1208/quests-template/blob/main/quest-24/SPEC.md)：書く仕様書

外のサイト（参考。クエストの中にリンクはなく、名前だけ出てくる）

- RFC 2119：https://www.rfc-editor.org/rfc/rfc2119
- Quest 23 の `SPEC.md` が、書き方の見本になる
