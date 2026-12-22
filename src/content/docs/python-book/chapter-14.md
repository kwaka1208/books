---
title: "第14回 引き継ぎの準備"
description: "自分のモジュールを作り、関数を別のファイルにまとめます。次に読む人のための README を書き、GitHub に置きます。"
sidebar:
  order: 402
---

## この回で学ぶこと

- 関数を別のファイル（モジュール）に分けて、`import` で使える
- プログラムの使い方を、README に書ける
- 作ったものを GitHub に置ける

## 小テスト

**問1** 次のコードを実行すると、最後に何が表示されますか。

```python
counts = {"tea": 0, "coffee": 0}
for item in ["tea", "coffee", "tea"]:
    counts[item] = counts[item] + 1
print(counts)
```

**問2** 次のコードを実行すると、何が表示されますか。

```python
counts = {"tea": 2, "coffee": 5, "juice": 3}
best = ""
most = 0
for item in counts:
    if counts[item] > most:
        best = item
        most = counts[item]
print(best)
```

**問3** `import matplotlib.pyplot as plt` の `as plt` は、何のために書いていますか。

## 物語：次の人へ

インターンも、残り2日になった。

「Northwind Lunch、インターンが終わっても食堂で使い続けることになったよ」

Misaki がそう言って、少し笑った。

「で、ここからが大事な仕事。次にこのプログラムを触る人のために、引き継ぎの準備をしよう」

画面には、これまでのファイルが並んでいる。`stage1.py`、`stage2.py`……。どれに何が入っているのか、作った自分でも、ときどき迷う。

「部品は部品で1つのファイルにまとめる。使い方は README に書く。それから、みんなが見られる場所に置く。Northwind では GitHub を使ってる」

GitHub。名前だけは聞いたことがある。

「最初は、ファイルを置くだけでいいよ。……いつか、ここでいっしょに仕事をする日が来るかもね」

**今日の依頼**

> From: Misaki
>
> 件名：引き継ぎの準備
>
> 関数を部品のファイル `lunch.py` にまとめてください。使い方を README に書いて、GitHub に置くところまでお願いします。

## 説明：モジュールと README

### 自分の道具箱を作る：モジュール

第11回では `import csv` で、Python に付いてくる道具を借りました。自分で書いた `.py` のファイルも、同じように借りられます。借りられるファイルを**モジュール**といいます。

配られた `lunch.py` には、値段表 `prices` と、これまでに作った関数が入っています。同じフォルダのファイルからは、次のように使えます。

```python
import lunch

lunch.show_menu()
print(lunch.points(7))
print(lunch.prices["soup"])
```

`import lunch` と書くと、`lunch.py` の中の関数や変数を、`lunch.名前` で使えます。`.py` は書きません。

名前を指定して借りると、`lunch.` を付けずに使えます。

```python
from lunch import points

print(points(8))
```

### モジュールでよく出るエラー

`import` するファイルが見つからないと、`ModuleNotFoundError` になります。ファイルの名前の打ち間違いか、同じフォルダに置いていないかを確かめます。

```
ModuleNotFoundError: No module named 'lunchh'
```

モジュールの中にない名前を使うと、`AttributeError` になります。

```
    lunch.show_receipt("Taro", ["curry", "soup", "curry"])
    ^^^^^^^^^^^^^^^^^^
AttributeError: module 'lunch' has no attribute 'show_receipt'
```

「モジュール `lunch` には `show_receipt` がない」と言っています。関数を移し忘れたか、`lunch.py` を保存していないときに出ます。

### Colab で lunch.py を直す

Colab のノートブックには、`%%writefile lunch.py` で始まるセルがあります。このセルの中身が `lunch.py` になります。中身を直したら、▶ を押して保存してから、ステージのセルを実行します。

### README：最初に読んでもらう説明書

**README** は、プログラムと同じフォルダに置く説明書です。初めて見た人が、最初に開くファイルです。この本では `README.md` という名前で、Markdown という書き方で書きます。

```markdown
# Northwind Lunch

社員食堂の注文を受け付けて、合計の金額とポイントを計算するプログラムです。

## 使い方

ターミナルで、このフォルダに移動して次のように打ちます。

    python3 stage2.py

## ファイル

- lunch.py：値段表と、計算をする部品
- stage2.py：lunch.py の部品を使って、レシートを表示する

## 作った人

Taro（Northwind インターン）
```

- `#` で始まる行は見出し。`#` が1つなら大きな見出し、2つならその下の見出し
- `- ` で始まる行は、箇条書き
- 行の頭にスペースを4つ入れると、コマンドやコードをそのまま見せられる

### GitHub に置く

GitHub は、プログラムのファイルを置いて、ほかの人と共有するためのサービスです。ファイルを置く場所を**リポジトリ**といいます。

1. GitHub にサインインする（アカウントを作ってよいかは、授業の指示に従う）
2. 新しいリポジトリを作る。名前は `northwind-lunch` など
3. 「Add file」から「Upload files」を選び、`lunch.py`・`stage2.py`・`README.md` をアップロードする
4. 「Commit changes」を押して保存する

リポジトリのページを開くと、README の中身が、見出しや箇条書きの形で表示されます。

> **気をつけること**
>
> 公開したリポジトリは、世界中の誰でも見られます。本名、学校名、住所、メールアドレスなどは書きません。README の「作った人」も、ニックネームにします。

### Misaki のメモ

- 部品のファイル（`lunch.py`）には関数と値段表だけを置き、`print` などで何かを動かす行は書かない。借りただけで何かが動くと、使う人が困る
- README は、未来の自分のためにも書く。1か月後の自分は、他人と同じくらい何も覚えていない
- GitHub の画面の言葉は、ときどき変わる。見つからないときは、似た言葉のボタンを探す

## 実習：ステージ1〜3

### ステージ1：道具箱を借りる

`stage1.py` に、`lunch.py` の部品を借りて、値段表と、カレーとスープのポイントを表示するプログラムを書いてください。`stage1.py` の中に、値段の辞書や関数を書いてはいけません。

```
=== Northwind Lunch ===
curry: 7 dollars
ramen: 8 dollars
salad: 4 dollars
soup: 3 dollars
sandwich: 6 dollars
curry: 4 points
soup: 2 points
```

### ステージ2：道具箱にしまう

`stage2.py` には、レシートを表示する関数 `show_receipt` が書いてあります。この関数を `lunch.py` に移し、`stage2.py` からは消してください。`stage2.py` では、`lunch.py` に移した `show_receipt` を借りて、2人分のレシートを表示します。

`lunch.py` に移すときは、関数の中の `lunch.prices` や `lunch.total` の `lunch.` を消します。`lunch.py` の中からは、同じファイルの変数や関数を、そのまま使えるからです。

画面の表示は、移す前と同じです。

```
--- Receipt: Taro ---
curry 7
soup 3
curry 7
Total: 17 dollars
Points: 10
--- Receipt: Aki ---
salad 4
Total: 4 dollars
Points: 2
```

チェックは、`stage2.py` の中に `def` が残っていないかと、`lunch.py` の `show_receipt` を別の名前と注文で呼んだときの表示も確かめます。

### ステージ3（挑戦）：README を書く

配られた `README.md` に、このプログラムの説明を書いてください。

- 1行目の題の下に、何をするプログラムかを1〜2行で書く（「（ここに…）」の行は書きかえる）
- 「## 使い方」に、動かすコマンドを書く
- 「## ファイル」に、`lunch.py` と `stage2.py` が何のファイルかを書く
- 「## 作った人」に、ニックネームを書く

チェックは、見出しがそろっているかと、それぞれの下が空でないかを確かめます。書けたら、`lunch.py`・`stage2.py`・`README.md` を GitHub に置いてみましょう（GitHub に置けたかどうかは、チェックでは確かめません）。

## クリアしたら

ステージ2に合格すると、Misaki のひとことが表示されます。

```
Misaki: 部品は lunch.py、動かす手順は stage2.py。分けておくと、次の人が迷わない。
```

**振り返り（紙に書いて出す）**

1. 部品と手順をファイルで分けると、何がよくなった？
2. 自分の README を初めて読む人は、何に困りそう？
