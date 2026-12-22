---
title: "Quest 20: The Release Notes"
pagefind: false
sidebar: {"label": "20 The Release Notes"}
---

- 回：第11回（リリースノート）
- 種類：書くクエスト・2ステージ
- 原本：[quests/quest-20/](https://github.com/kwaka1208/quests-template/tree/main/quest-20)

v2.0 の準備は完了。最後の仕事は 2.0.0 のリリースノート。Haruka が Contributors（貢献者）の欄を指さす。「ここに、きみの名前も入る。ポイントを直したのは、きみだから」。

## このクエストで経験できること

- コミットの一覧から、リリースノート（CHANGELOG）を英語で書く
- 利用者に関係のある変更だけを選び、利用者に見えない変更（内部の整理など）は書かない
- Keep a Changelog の見出し（Added・Changed・Deprecated・Removed・Fixed）に分ける
- 互換性のなくなる変更（コミットの `!`）に **BREAKING** と書き、非推奨には代わりに何を使うかを書く
- 貢献者の欄に、コミットした全員と自分の GitHub ID を `@` つきで載せる

前のクエスト（Quest 19）で読んだリリースノートを、今度は書く側に回ります。

## 進め方

1. `commits.txt`（1.5.0 から 2.0.0 までのコミット）を読む
2. ステージ1：`CHANGELOG.md` の 2.0.0 の `TODO` と `YYYY-MM-DD` を置き換え、利用者に見えるコミットについて `### Added` と `### Fixed` を書く。`python check.py --stage 1` → `python quest.py --stage 1`
3. ステージ2：互換性のない変更2つを `### Changed`・`### Removed` に BREAKING つきで書き、`points_rate` の `### Deprecated` を書き、ファイルの最後に `## Contributors` を足す。`python check.py --stage 2 YOUR-ID` → `python quest.py --stage 2`
4. フラグを現場の Issue（**Submit a Flag**）で提出する

第11回は、現場のリリースで実際に学習者を貢献者として載せる活動と重ねます（[scripts/script-11.md](../../scripts/script-11/)）。

## 参照するサイトとドキュメント

外のサイト（参考。このクエストの `CHANGELOG.md` には名前だけ出てくる。リンクは Quest 19 の `CHANGELOG.md` にある）

- Keep a Changelog 1.1.0：https://keepachangelog.com/en/1.1.0/
- Semantic Versioning：https://semver.org/

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-20/README.md)：「コミットから CHANGELOG へ」
- [commits.txt](https://github.com/kwaka1208/quests-template/blob/main/quest-20/commits.txt)：コミットの一覧
- [CHANGELOG.md](https://github.com/kwaka1208/quests-template/blob/main/quest-20/CHANGELOG.md)：書くリリースノート
