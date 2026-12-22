---
title: "クエスト一覧"
pagefind: false
sidebar: {"label": "一覧", "order": 0}
---

Rookie Quest の25本のクエストについて、1本につき1ファイルで、中身をまとめたものです。クエストを選ぶとき、授業の準備をするとき、ほかの人にクエストを紹介するときに使ってください。

どのファイルにも、次の4つを書いています。

- タイトル
- そのクエストで経験できること
- 進め方
- クエストの中で参照するサイトとドキュメントへのリンク

答えの単語はここには書いていません。答えは `answers/`、ステージごとの要点は `hints/clear/` を見てください。

## すべてのクエストに共通の流れ

1. 現場の fork で codespace を開き、`quest-XX/` のフォルダに移る（毎回、最初に「Sync fork」→ `git pull`）
2. フォルダの `README.md`（物語・進め方・困ったとき）を読む
3. 読むクエスト（奇数番）は、題材を読み、必要ならファイルを直して動かし、出てきた単語で `python quest.py --stage N` に答える
4. 書くクエスト（偶数番）は、英文を書いて `python check.py --stage N` に合格し、表示された単語で `python quest.py --stage N` に答える
5. 全ステージをクリアするとフラグが出る。元の現場の Issue の **Submit a Flag** のフォームで提出する
6. クリアすると、日本語の解説が表示される（あとから `python quest.py --explain` でも読める）

クエストに出てくる Web サイト **Northwind Developers**（Q&A フォーラムの Northwind Answers と、ライブラリのドキュメント）は、次のアドレスにあります。クエストの README では `__SITE_URL__` と書いてあり、公開のときに置き換わります。

- https://books.crssrds.jp/northwind-developers/

## 一覧

| 回 | ジャンル | 読む | 書く |
| --- | --- | --- | --- |
| 1 | README | [Quest 0: The First Day](../quests/quest-00/) | （クエストなし） |
| 2 | エラーメッセージ | [Quest 1: The Broken Build](../quests/quest-01/) | [Quest 2: The Kind Error](../quests/quest-02/) |
| 3 | `--help` | [Quest 3: The Strict Server](../quests/quest-03/) | [Quest 4: The Clear Help](../quests/quest-04/) |
| 4 | ドキュメント | [Quest 5: The Docs Room](../quests/quest-05/) | [Quest 6: The Docs Writer](../quests/quest-06/) |
| 5 | Issue | [Quest 7: The Support Desk](../quests/quest-07/) | [Quest 8: The Bug Report](../quests/quest-08/) |
| 6 | Q&A サイト | [Quest 9: The Help Forum](../quests/quest-09/) | [Quest 10: The Good Question](../quests/quest-10/) |
| 7 | コードコメント | [Quest 11: The Code Notes](../quests/quest-11/) | [Quest 12: The Docstring Desk](../quests/quest-12/) |
| 8 | Pull Request | [Quest 13: The Review Board](../quests/quest-13/) | [Quest 14: The Proposal](../quests/quest-14/) |
| 9 | 中間のまとめ | [Quest 15: Sprint Review I](../quests/quest-15/) | [Quest 16: Sprint Review II](../quests/quest-16/) |
| 10 | コードレビュー | [Quest 17: The Review Room](../quests/quest-17/) | [Quest 18: The Reviewer](../quests/quest-18/) |
| 11 | リリースノート | [Quest 19: The Release Desk](../quests/quest-19/) | [Quest 20: The Release Notes](../quests/quest-20/) |
| 12 | 技術ブログ | [Quest 21: The Postmortem Room](../quests/quest-21/) | [Quest 22: The Devlog](../quests/quest-22/) |
| 13 | 仕様書 | [Quest 23: The Spec Room](../quests/quest-23/) | [Quest 24: The Spec Writer](../quests/quest-24/) |

第14・15回はクエストがなく、新人のためのクエストを `welcome/` に作って解き合います（手順は [templates/quests/welcome/README.md](https://github.com/kwaka1208/quests-template/blob/main/welcome/README.md)）。

各回の場面は [docs/story_ja.md](../story/)、クエストの割り当ては [docs/quest-plan.md](../plan/) が正本です。
