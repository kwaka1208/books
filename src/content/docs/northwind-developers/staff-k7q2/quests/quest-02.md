---
title: "Quest 2: The Kind Error"
pagefind: false
sidebar: {"label": "02 The Kind Error"}
---

- 回：第2回（エラーメッセージ）
- 種類：書くクエスト・2ステージ
- 原本：[quests/quest-02/](https://github.com/kwaka1208/quests-template/tree/main/quest-02)

社内のランチ端末（キオスク）が、1文字打ちまちがえただけで `ERROR!!!` と怒鳴る。カスタマーサポートの Yui に、メッセージを書き直してほしいと頼まれる。

## このクエストで経験できること

- 相手を責めずに「何が起きたか」と「次に何をすればよいか」を伝える、短い英語のエラーメッセージを書く
- 乱暴な文を、落ち着いた丁寧な文に直す
- プレースホルダー（`{...}`）を使って、相手が打った値などをメッセージに入れる

前のクエスト（Quest 1）で読んだエラーメッセージを、今度は書く側に回ります。

## 進め方

1. `python kiosk.py` で端末を動かし、どんなメッセージが出るか見る
2. ステージ1：`messages.json` の乱暴なメッセージ3つを、落ち着いた丁寧な文に書き直す。`python check.py --stage 1` に合格したら、表示された単語で `python quest.py --stage 1` に答える
3. ステージ2：同じ3つを、短い2文（何が起きたか／次に何をすればよいか）にし、プレースホルダーで情報を見せる。`python check.py --stage 2` → `python quest.py --stage 2`
4. フラグを現場の Issue（**Submit a Flag**）で提出する

編集するのは `messages.json` だけです（`kiosk.py`・`check.py` は編集しない）。英文の質は、教員がルーブリック（[docs/rubric.md](../../rubric/)）で評価します。

## 参照するサイトとドキュメント

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-02/README.md)：「優しいエラーメッセージとは」「プレースホルダー」の説明
- [messages.json](https://github.com/kwaka1208/quests-template/blob/main/quest-02/messages.json)：書き直すメッセージ
- [kiosk.py](https://github.com/kwaka1208/quests-template/blob/main/quest-02/kiosk.py)：ランチ端末

外のサイト：なし
