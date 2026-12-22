---
title: "第5回 注文を受ける"
description: "input で入力を受け取り、if で場合分けをします。行頭のスペース（インデント）の意味を学び、注文を受けるプログラムを作ります。"
sidebar:
  order: 201
---

## この回で学ぶこと

- `input` で、キーボードから打った文字を受け取れる
- `if`・`elif`・`else` で、条件によって動きを分けられる
- 行頭のスペース（インデント）で、どこまでが `if` の中かを決められる

## 小テスト

**問1** 次のコードを実行すると、何が表示されますか。

```python
prices = {"tea": 2, "coffee": 3}
print(prices["coffee"])
```

**問2** 次のコードを実行したあと、`prices` の中身はどうなっていますか。

```python
prices = {"tea": 2, "coffee": 3}
prices["tea"] = 4
prices["juice"] = 3
```

**問3** 次のコードは `KeyError: 'Tea'` になります。何を直せばよいですか。

```python
prices = {"tea": 2, "coffee": 3}
print(prices["Tea"])
```

## 物語：窓口に立つ

インターン2週目。今日は Yui の隣の席だ。Yui は、社内の困りごとの窓口を担当している。

「食堂の注文、いまは紙に書いて渡してるんだけど、読めない字があって困ってるんだって」

Yui は、手書きの注文票を何枚か見せてくれた。「カレ一」「らーめん」「Curry」。同じものでも書き方がばらばらだ。

「だから、画面で注文を受けたいんだ。……あ、ごめん、まだ早いか。まずは1人分、1品だけでいいよ」

メニュー表を表示するだけなら、もうできる。でも今度は、相手の答えによって、返事を変えないといけない。

「メニューにあるものなら値段を言って、ないものなら謝る。窓口の基本だね」

**今日の依頼**

> From: Yui
>
> 件名：注文の受け付け
>
> 品名を入力してもらい、メニューにあれば値段を、なければ「今日はありません」と表示するプログラムを作ってください。

## 準備：入力のあるプログラムの動かし方

この回から、プログラムが途中で入力を待つようになります。

> **Colab の人**
>
> ▶ を押すと、まずプログラムが動き、入力欄が出ます。答えを打って Enter を押します。そのあとチェックが、決めた入力を自動で流し込んで、何回か動かします。

> **ターミナルの人**
>
> `python3 stage1.py` で動かすと、入力を待って止まります。答えを打って Enter を押します。チェック（`python3 check.py --stage 1`）は、決めた入力を自動で流し込んで、何回か動かします。

チェックの画面には、入力した文字も、打ったときと同じように1行で表示されます。

## 説明：input と if

### 入力を受け取る

`input("質問")` は、質問を表示して、入力を待ちます。Enter が押されると、打った文字を文字列として返します。返ってきた文字列は、変数に入れて使います。

```python
name = input("Name: ")
print(f"Hello, {name}!")
```

```
Name: Taro
Hello, Taro!
```

1行目の `Taro` は、自分で打った文字です。

### 条件で分ける

`if 条件:` の下に、条件が成り立つときにする仕事を書きます。`else:` の下には、成り立たないときの仕事を書きます。

```python
item = input("Order: ")
if item in prices:
    print(f"{item}: {prices[item]} dollars")
else:
    print(f"Sorry, no {item} today.")
```

`item in prices` は「`item` が辞書 `prices` のキーにあるか」という条件です。条件には、ほかに次のような書き方があります。

| 書き方 | 意味 |
| --- | --- |
| `a == b` | a と b が等しい |
| `a != b` | a と b が等しくない |
| `a in b` | a が b の中にある（辞書ならキー、リストなら要素） |

`=` が1つだと「入れる」、2つ `==` だと「等しいか比べる」です。

条件が3つ以上に分かれるときは、間に `elif 条件:` を入れます。上から順に調べて、最初に成り立ったところだけが実行されます。

```python
if item == "":
    print("Please type a menu item.")
elif item in prices:
    print(f"{item}: {prices[item]} dollars")
else:
    print(f"Sorry, no {item} today.")
```

`""` は、中身が空の文字列です。何も打たずに Enter を押すと、`input` は `""` を返します。

### インデント：行頭のスペースが「中」を決める

`if` の下の行の頭には、スペースを4つ入れます。これを**インデント**といいます。Python は、インデントのそろった行を「`if` の中」と読みます。インデントをやめた行からは、`if` の外です。

```python
item = input("Order: ")
if item in prices:
    print(f"{item}: {prices[item]} dollars")
    print("Thank you!")
else:
    print(f"Sorry, no {item} today.")
print("Next, please.")
```

`Thank you!` は、メニューにあったときだけ表示されます。`Next, please.` はインデントしていないので、どちらの場合も表示されます。

### インデントと if でよく出るエラー

`if` の下の行にインデントがないと、`IndentationError` になります。

```
    print("Please type a menu item.")
    ^^^^^
IndentationError: expected an indented block after 'if' statement on line 4
```

「4行目の if のあとに、インデントした行があるはず」と言っています。逆に、いらないところにインデントがあると、`IndentationError: unexpected indent`（思いがけないインデント）になります。第1回で、行の頭にスペースを入れてはいけなかったのは、このためです。

`if` の行の最後の `:` を忘れると `SyntaxError: expected ':'` になります。`==` のつもりで `=` と書くと、次のエラーになります。

```
    if item = "curry":
       ^^^^^^^^^^^^^^
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```

### Misaki のメモ

- インデントは、半角スペース4つ。エディターの Tab キーで入れてもよい（多くのエディターは、Tab を押すとスペース4つを入れる）
- 全角スペースが混ざると `SyntaxError: invalid non-printable character U+3000` になる。見た目では区別できない
- `if`・`elif`・`else` の行の最後には、必ず `:`
- `input` が返すのは、いつも文字列。`7` と打っても、`"7"` という文字列になる（第6回で扱う）

## 実習：ステージ1〜3

### ステージ1：名前をたずねる

`Name: ` と表示して名前を入力してもらい、あいさつを表示するプログラムを書いてください。`Name:` のあとのスペースを忘れずに。

```
Name: Taro
Hello, Taro!
```

チェックは、`Taro` と `Aki` を入力して、2回動かします。

### ステージ2：注文を受ける

`Order: ` と表示して品名を入力してもらいます。メニューにあれば値段と `Thank you!` を、なければ `Sorry, no ○○ today.` を表示します。どちらの場合も、最後に `Next, please.` を表示します。

メニューにあるとき：

```
Order: curry
curry: 7 dollars
Thank you!
Next, please.
```

メニューにないとき：

```
Order: pizza
Sorry, no pizza today.
Next, please.
```

チェックは `curry`・`soup`・`pizza` を入力して、3回動かします。

### ステージ3（挑戦）：崩れた段

前のインターンが書いた `stage3.py` は、インデントが崩れていて動きません。エラーを読んで、1つずつ直してください。

直したら、Yui からの追加の依頼です。

「水を頼む人がいるんだ。水はメニューにないけど、無料で出せるよ」

`water` と入力されたときだけ、`Water is free.` と表示するようにしてください。

```
Order: water
Water is free.
Next, please.
```

チェックは `salad`・何も打たない Enter・`water`・`Curry` を入力して、4回動かします。

## クリアしたら

ステージ2に合格すると、Yui のひとことが表示されます。

```
Yui: メニューにないものを頼まれても、ちゃんと答えられる。これなら窓口に出せるよ。
```

**振り返り（紙に書いて出す）**

1. `Next, please.` を `if` の中に入れたら、どうなる？ なぜ？
2. `Curry` と入力したら、どう表示された？ 窓口の人として、どうするのがよいと思う？
