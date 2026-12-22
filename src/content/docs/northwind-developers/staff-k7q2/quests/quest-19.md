---
title: "Quest 19: The Release Desk"
pagefind: false
sidebar: {"label": "19 The Release Desk"}
---

- 回：第11回（リリースノート）
- 種類：読むクエスト・3ステージ
- 原本：[quests/quest-19/](https://github.com/kwaka1208/quests-template/tree/main/quest-19)

Northwind Lunch v2.0 のリリース日。注文を大きな画面に出す kitchen-display を 3.0 に更新したら、いつもの起動方法で動かない。「勘でいじらないで。何が変わったかは CHANGELOG に書いてある」。

## このクエストで経験できること

- リリースノート（CHANGELOG）を読み、Added・Changed・Deprecated・Removed の違いを知る
- バージョン番号（semver：MAJOR.MINOR.PATCH）の意味を知り、MAJOR が上がると古いものが動かなくなることがあると知る
- 古い起動方法と設定ファイルを、新しい版に合わせて直す
- エラー（止まる）と警告（`DeprecationWarning`。動くが、いずれ消える）の違いを知り、移行ガイドを読んで警告を消す

## 進め方

1. `python display.py --fullscreen` を実行し、ツールが何と言うか読む
2. ステージ1：`CHANGELOG.md` を読み、正しい起動方法でディスプレイを起動する。画面の合言葉を答える
3. ステージ2：2.1 向けに書かれた `display.json` を、`CHANGELOG.md` を読んで直し、もう一度起動する。設定の合言葉を答える
4. ステージ3：まだ出る `DeprecationWarning` を、`MIGRATION.md` を読んで `display.json` を直して消す。警告なしの合言葉を答える
5. フラグを現場の Issue（**Submit a Flag**）で提出する

`display.py` は編集しません。

## 参照するサイトとドキュメント

外のサイト（`CHANGELOG.md` の冒頭からリンク）

- Keep a Changelog 1.1.0：https://keepachangelog.com/en/1.1.0/
- Semantic Versioning：https://semver.org/

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-19/README.md)：「CHANGELOG の読み方」「バージョン番号（semver）」「警告とエラー」
- [CHANGELOG.md](https://github.com/kwaka1208/quests-template/blob/main/quest-19/CHANGELOG.md)：kitchen-display のリリースノート
- [MIGRATION.md](https://github.com/kwaka1208/quests-template/blob/main/quest-19/MIGRATION.md)：2.x から 3.0 に移るためのガイド
- [display.json](https://github.com/kwaka1208/quests-template/blob/main/quest-19/display.json)：直す設定
