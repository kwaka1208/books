---
title: "Quest 3: The Strict Server"
pagefind: false
sidebar: {"label": "03 The Strict Server"}
---

- 回：第3回（`--help`）
- 種類：読むクエスト・3ステージ
- 原本：[quests/quest-03/](https://github.com/kwaka1208/quests-template/tree/main/quest-03)

運用担当の Daiki の管理ツール `nwctl` は、正しく呼ばないと絶対に動かない。でも、help と頼めば呼び方だけは必ず教えてくれる。

## このクエストで経験できること

- 知らないコマンドの使い方を、help の表示だけで読み解く
- usage 行の記号（`[ ]`、`{ }`、`...` など）の意味と、既定値の読み方を知る
- サブコマンドごとに別の help があることを知る（`nwctl.py deploy --help` など）
- `git log -h`（短い一覧）と `git log --help`・Web の公式ドキュメント（全部）の違いを知り、オプションでコミットを絞り込む

## 進め方

1. `python nwctl.py` を実行し、エラーと help を読む（`nwctl.py` は編集しない）
2. ステージ1：help から、ログのレベルの既定値を読み取って答える
3. ステージ2：`deploy` サブコマンドの help を読み、承認のやり方に従って `staging` にデプロイする。表示された単語を答える
4. ステージ3：`python history.py --setup` で50個のコミットがある履歴を作り、`cd history` で移る。`git log` のオプション（作者やメッセージで絞り込むもの）を調べて、Daiki が書いたバックアップのコミットを探し、合言葉を答える
5. フラグを現場の Issue（**Submit a Flag**）で提出する

## 参照するサイトとドキュメント

外のサイト

- git log の公式ドキュメント：https://git-scm.com/docs/git-log （ステージ3。`git log --help` と同じ内容）

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-03/README.md)：「help の出し方」「usage 行の読み方」「履歴（ステージ3）」
- [nwctl.py](https://github.com/kwaka1208/quests-template/blob/main/quest-03/nwctl.py)：管理ツール（help が題材）
- [history.py](https://github.com/kwaka1208/quests-template/blob/main/quest-03/history.py)：履歴を作る（ステージ3）
