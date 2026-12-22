---
title: "Quest 1: The Broken Build"
pagefind: false
sidebar: {"label": "01 The Broken Build"}
---

- 回：第2回（エラーメッセージ）
- 種類：読むクエスト・3ステージ
- 原本：[quests/quest-01/](https://github.com/kwaka1208/quests-template/tree/main/quest-01)

出社2日目。ビルドがエラーで止まり、チームリーダーの Haruto が頭を抱えている。先輩の Misaki に「そのメッセージ、読んで直してみない？」と言われる。

## このクエストで経験できること

- Python の Traceback を下から読み、エラーの種類と原因の場所を突き止める
- JSON の構文エラーで、エラーが指す行と本当の原因の行が違うことを知る
- git のマージ衝突を、`git status` などが表示する案内文を読んで解消する（`git add`・`git commit` を使う）

## 進め方

1. `python build.py` でビルドを動かし、出てきたメッセージを読む（`build.py` は何回動かしてもよい。編集はしない）
2. ステージ1：Traceback の最終行から、見つからないキーを答える。`settings.json` を直してもう一度ビルドする
3. ステージ2：別の JSON ファイル（`package.json`）が壊れている。エラーが示す行ではなく、本当のまちがいの行を見つけて直し、その行番号を答える
4. ステージ3：`python checklist.py --setup` で練習用のリポジトリを作る。`git status` を読んでマージ衝突を解消し、`python checklist.py` を実行して合言葉を答える
5. フラグを現場の Issue（**Submit a Flag**）で提出する

## 参照するサイトとドキュメント

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-01/README.md)：進め方と「Traceback の読み方」
- [settings.json](https://github.com/kwaka1208/quests-template/blob/main/quest-01/settings.json)・[package.json](https://github.com/kwaka1208/quests-template/blob/main/quest-01/package.json)：直す設定ファイル
- [build.py](https://github.com/kwaka1208/quests-template/blob/main/quest-01/build.py)：ビルド（エラーメッセージを出す）
- [checklist.py](https://github.com/kwaka1208/quests-template/blob/main/quest-01/checklist.py)：リリースのチェックリスト（ステージ3）

外のサイト：なし
