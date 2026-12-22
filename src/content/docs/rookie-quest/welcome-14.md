---
title: "第14回 新人のためのクエストを作る"
description: "来月入ってくる新人のために、英語の README だけで解ける小さなクエストを作り、プルリクエストで現場に出します。後半は、班の人が作ったクエストを README だけを頼りに解きます。"
sidebar:
  order: 314
---

| 回 | ジャンル | 種類 | 現場のフォルダ |
| --- | --- | --- | --- |
| 第14回 | README（案内する側） | 書く | `welcome/` |

## 物語

来月、Northwind に新しい人が入ってくる。初日のあなたが README を読んで Wi-Fi の合言葉を探したように、今度は、あなたが案内する番だ。

## 決まり

現場の `welcome/` フォルダには、みんなが作った「新人のためのクエスト」が入ります。1人1つ、`welcome/YOUR-ID/` に作ります。

- クエストの README（`README.md`）は**英語**で書きます。ひな型は現場の `welcome/_template/README.md` です
- 答えは**英語の単語1つ**です。README をよく読めばたどり着けるようにします
- README のほかに、ファイルを1つ以上置きます（メモ、設定ファイル、小さな Python のプログラムなど）。
  答えは、そのファイルを読んだり実行したりして見つかるようにします
- **答えの単語を、そのまま README に書かないでください**
- 本名や、学校・会社の名前は書きません。現場は、だれでも読めます
- 変えてよいのは、自分のフォルダ `welcome/YOUR-ID/` の中だけです

Quest 0 を思い出してみましょう。Prerequisites、Usage、Troubleshooting、Note……。
どの見出しに何を書けば、初めての人が迷わないでしょうか。

## 前半：作る

1. codespace のターミナルで、リポジトリのいちばん上のフォルダに移動し、新しいブランチを作り、ひな型をコピーします。`YOUR-ID` は、あなたの GitHub ID にします。

       git switch main
       git switch -c welcome-quest
       cp -r welcome/_template welcome/YOUR-ID

2. `welcome/YOUR-ID/README.md` の `TODO` を、すべて英語で書きかえます。ほかのファイルも足します。
3. 自分で一度、README だけを見て解いてみます。
4. 自分のフォルダだけをコミットし、push します。

       git add welcome/YOUR-ID
       git commit -m "feat: add a welcome quest by YOUR-ID"
       git push -u origin welcome-quest

5. [Quest 14](/rookie-quest/quest-14/) と同じように、元の現場へプルリクエストを出します。
   この変更には Issue がないので、`Closes #` の行は消してかまいません。
   プルリクエストの自動チェックは、`TODO` が残っていると ❌ になります。書きかえて、同じブランチに push し直しましょう。

前半の終わりに、先生がまとめてマージします。

## 後半：ほかの人のクエストを遊ぶ

1. 自分の fork で **Sync fork** → **Update branch** を押し、codespace で取り込みます。

       git switch main
       git pull

2. 授業で先生が示す組み合わせの表で、だれのクエストを遊ぶかを確かめます。
   そのクエストを、**README だけを頼りに**解きます。作った人に質問してはいけません。
3. 答えがわかったら、作った人に直接伝えます。
4. 元の現場のリポジトリで **Issues** → **New issue** を開き、**Welcome quest feedback** のフォームで Issue を出します。どこで迷ったかを英語で書きます。
   **答えは書きません。**
