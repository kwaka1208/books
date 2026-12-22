---
title: "Quest 14: The Proposal"
pagefind: false
sidebar: {"label": "14 The Proposal"}
---

- 回：第8回（Pull Request）
- 種類：書くクエスト・3ステージ（ステージ3は現場に本物の PR を出す）
- 原本：[quests/quest-14/](https://github.com/kwaka1208/quests-template/tree/main/quest-14)

「ポイントの謎」の修正が自分に回ってきた。コードは直し、diff もできている。あとはプルリクエストを出すだけ。そして最後に、現場に本物のプルリクエストを出す。

## このクエストで経験できること

- Pull Request のタイトルを `type: subject` の形で英語で書く
- 説明文に Summary・Changes・How to test と `Closes #N` を書く。Changes には diff にあるものだけを、もれなく書く
- 本物の GitHub の流れを一通り体験する：Issue Form で Issue を立てる → fork でブランチを作る → 1つのファイルだけをコミットして push → upstream（元の現場）へ PR を出す
- 自分のページ（`team/YOUR-ID.md`）を英語で書く。本名や学校・会社の名前は書かない（公開されるため）

前のクエスト（Quest 13）で読んだ Pull Request を、今度は書く側に回ります。

## 進め方

1. `issue-52.md`（直す Issue）と `change.diff`（あなたの変更）を読む
2. ステージ1：`pr.md` の1行目にタイトルを書く。`python check.py --stage 1` → `python quest.py --stage 1`
3. ステージ2：`pr.md` に説明文の3つの節と `Closes #52` を書く。`python check.py --stage 2` → `python quest.py --stage 2`
4. ステージ3（現場の fork の codespace だけで進める）
   1. 元の現場の Issue Form で **Team page** の Issue を立てる（タイトルの最後に自分の GitHub ID）。Issue の番号を覚える
   2. リポジトリのいちばん上で `git switch -c team-page`
   3. `team-page.md` を `team/YOUR-ID.md` にコピーし、`TODO` をすべて英語で書きかえる
   4. `git add team/YOUR-ID.md`（`git add .` にしない）→ `git commit` → `git push -u origin team-page`
   5. 自分の fork で **Compare & pull request** を押し、base が元の現場になっていることを確かめて、ステージ1・2 の決まりでタイトルと説明文（`Closes #` に手順1の番号）を書いて出す
   6. `git switch main` で戻り、`quest-14/` で `python check.py --stage 3` → `python quest.py --stage 3`
5. フラグを現場の Issue（**Submit a Flag**）で提出する

ステージ3 の PR はマージしません。第10回に班の人が Quest 18 でレビューし、そのあと教員がマージします。現場の PR チェック（タイトルの形式、保護ファイル、リンク切れ、残った `TODO`）も自動で動きます。

## 参照するサイトとドキュメント

GitHub のページ

- 現場の Issue Form の選択画面：`https://github.com/kwaka1208/<現場のリポジトリ>/issues/new/choose`（**Team page** を選ぶ。クエストの README では `__OWNER__/__QUESTS_REPO__` と書いてあり、公開のときに置き換わる）
- 自分の fork のページ（**Compare & pull request**）と、元の現場の **Pull requests** のタブ

クエストの中のファイル

- [README.md](https://github.com/kwaka1208/quests-template/blob/main/quest-14/README.md)：「タイトル」「説明文」「ステージ3：チームのページ」の手順
- [issue-52.md](https://github.com/kwaka1208/quests-template/blob/main/quest-14/issue-52.md)：直す Issue
- [change.diff](https://github.com/kwaka1208/quests-template/blob/main/quest-14/change.diff)：あなたの変更
- [pr.md](https://github.com/kwaka1208/quests-template/blob/main/quest-14/pr.md)：書くタイトルと説明文
- [team-page.md](https://github.com/kwaka1208/quests-template/blob/main/quest-14/team-page.md)：チームのページのひな型（ステージ3）
- 現場の `team/README.md`（チームのページの案内。原本は [templates/quests/team/](https://github.com/kwaka1208/quests-template/blob/main/team)）
