---
title: "Quest 23: The Spec Room"
pagefind: false
sidebar: {"label": "23 The Spec Room"}
---

- 回：第13回（仕様書）
- 種類：読むクエスト・3ステージ
- 原本：[quests/quest-23/](https://github.com/kwaka1208/quests-template/tree/main/quest-23)

チームの話題はもう v3。Haruto が、ランチアプリがキッチンに送るファイルの形式 NOX 1.0 の仕様書を共有した。Daiki・Kaito・Haruka が作った書き出し（exporter）の案が、仕様に合っているか確かめてほしいと頼まれる。

## このクエストで経験できること

- 仕様書（spec）を読み、MUST・MUST NOT・SHOULD・MAY（RFC 2119）の強さの違いを知る
- 実装の出力やデータが仕様を守っているかを、決まりの番号と照らし合わせて確かめる
- SHOULD を守っていないだけなら「違反」ではないことを知る
- 仕様どおりのファイルを自分で作り、検証ツールで確かめる

## 進め方

1. `SPEC.md` を読む
2. ステージ1：`python plan_daiki.py`・`plan_kaito.py`・`plan_haruka.py` を実行し、出力を `SPEC.md` と比べる。MUST NOT の決まりを破っている案を書いた人と、決まりの番号を答える
3. ステージ2：古いシステムのファイル `sample.nox` から、MUST の決まりを破っている注文の ID を答える
4. ステージ3：注文を3つ以上入れた `my-orders.nox` を自分で書き、`python validate.py my-orders.nox` を実行する。合言葉を答える
5. フラグを現場の Issue（**Submit a Flag**）で提出する

クエストのファイルは編集せず、ステージ3で新しいファイル `my-orders.nox` を作ります。

## 参照するサイトとドキュメント

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-23/README.md)：「言葉の強さ（RFC 2119）」「確かめ方」
- [SPEC.md](https://github.com/kwaka1208/quests-template/blob/main/quest-23/SPEC.md)：NOX 1.0 の仕様書
- [plan_daiki.py](https://github.com/kwaka1208/quests-template/blob/main/quest-23/plan_daiki.py)・[plan_kaito.py](https://github.com/kwaka1208/quests-template/blob/main/quest-23/plan_kaito.py)・[plan_haruka.py](https://github.com/kwaka1208/quests-template/blob/main/quest-23/plan_haruka.py)：書き出しの3つの案（ステージ1）
- [sample.nox](https://github.com/kwaka1208/quests-template/blob/main/quest-23/sample.nox)：古いシステムのファイル（ステージ2）
- [validate.py](https://github.com/kwaka1208/quests-template/blob/main/quest-23/validate.py)：自分のファイルを確かめる（ステージ3）

外のサイト（参考。クエストの中にリンクはなく、名前だけ出てくる）

- RFC 2119：https://www.rfc-editor.org/rfc/rfc2119
