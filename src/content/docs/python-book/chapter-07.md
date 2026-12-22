---
title: "第7回 お昼のピーク"
description: "for と while でくり返しを学びます。メニューを1行ずつ並べ、done と入力されるまで注文を受け続け、ピークの注文を集計します。"
sidebar:
  order: 203
---

## この回で学ぶこと

- `for` で、リストや辞書の中身を1つずつ取り出して、同じ仕事をくり返せる
- `while` で、条件が成り立つあいだ、仕事をくり返せる
- くり返しの中で、合計や個数を数えられる

## 小テスト

**問1** 次のコードを実行すると、何が表示されますか。

```python
price = 8
count = 3
print(f"Total: {price * count} dollars")
```

**問2** 次のコードで `2` と入力すると、何が表示されますか。

```python
count = input("How many: ")
print(count * 3)
```

**問3** 次のコードを実行すると `TypeError: can only concatenate str (not "int") to str` になります。直し方を1つ書いてください。

```python
total = 14
print("Total: " + total)
```

## 物語：12時5分

12時を5分過ぎると、食堂の前に列ができる。

Yui に連れられて、初めてピークの時間の食堂を見に行った。画面の前で、注文の受け付けを試している人がいる。1人が2品、3品と頼むたびに、プログラムを最初から動かし直していた。

「1回動かすと、1品しか受け付けないからね」と Yui が言った。

それに、Haruka のメニュー表のことも思い出した。5品なら `print` を5行。メニューが増えるたびに、行を書き足すことになる。

「同じことを何度もするのは、コンピューターに任せよう。くり返しの書き方があるんだ」

**今日の依頼**

> From: Yui
>
> 件名：続けて注文を受けたい
>
> 1人のお客さんから、何品でも続けて注文を受けられるようにしてください。`done` と入力されたら受け付けを終えて、合計を表示します。

## 説明：くり返し

### for：1つずつ取り出してくり返す

`for 変数 in リスト:` と書くと、リストの中身を前から1つずつ変数に入れて、インデントした部分をくり返します。

```python
menu = ["curry", "ramen", "salad"]
for item in menu:
    print("- " + item)
```

```
- curry
- ramen
- salad
```

第3回で5行書いた `print` が、2行になりました。リストに何品あっても、この2行のままです。

辞書を `for` で回すと、キーが1つずつ取り出されます。値は、取り出したキーで調べます。

```python
prices = {"curry": 7, "ramen": 8}
for item in prices:
    print(f"{item}: {prices[item]} dollars")
```

```
curry: 7 dollars
ramen: 8 dollars
```

決まった回数だけくり返すときは、`range(回数)` を使います。`range(3)` は 0、1、2 を順に取り出します。

### くり返しの中で数える

合計や個数は、くり返しの前に `0` を入れた変数を作っておき、くり返しの中で足していきます。

```python
orders = ["curry", "soup", "curry"]
sales = 0
for item in orders:
    sales = sales + prices[item]
print(f"Sales: {sales} dollars")
```

`sales = sales + prices[item]` は「今の `sales` に値段を足したものを、新しい `sales` にする」という意味です。

### while：条件が成り立つあいだくり返す

`while 条件:` と書くと、条件が成り立つあいだ、インデントした部分をくり返します。

```python
count = 0
while count < 3:
    count = count + 1
    print(f"count: {count}")
```

```
count: 1
count: 2
count: 3
```

`done` と入力されるまで注文を受け続けるには、次の形にします。

```python
item = input("Order (or done): ")
while item != "done":
    print(f"You ordered {item}.")
    item = input("Order (or done): ")
print("Finished.")
```

くり返しの最後で、もう一度 `input` をしているところが大事です。これを忘れると、`item` がずっと変わらないので、くり返しが終わりません。

### 止まらなくなったら

くり返しが終わらなくなったら、プログラムを止めます。

- ターミナル：`Ctrl` キーを押しながら `C` を押す
- Colab：セルの左の ■（停止）を押す

チェックは、10秒たっても終わらないとき、または表示が多すぎるときに、途中で止めます。

### Misaki のメモ

- `for` と `while` の行の最後にも `:` を付ける。忘れると `SyntaxError: expected ':'`
- くり返したい行は、全部インデントする。インデントをやめた行は、くり返しが終わってから1回だけ動く
- `while` を書いたら「この条件は、いつか成り立たなくなるか？」を確かめる
- くり返しの前で `total = 0` を書き忘れると NameError、くり返しの中に書くと毎回 0 に戻る

## 実習：ステージ1〜3

### ステージ1：メニューを並べる

`for` を使って、`stage1.py` のリスト `menu` のメニューを、1行ずつ `- ` を付けて表示してください。

```
- curry
- ramen
- salad
- soup
- sandwich
```

チェックは、`menu` を3品のリストに変えても動くかを確かめます。

### ステージ2：続けて注文を受ける

最初に値段表を表示し、そのあと `done` と入力されるまで注文を受けるプログラムを書いてください。

- 値段表は、`for` を使って `prices` から作る
- メニューにある品は値段を表示して、合計に足す
- メニューにない品は `Sorry, no ○○ today.` と表示して、合計に足さない
- `done` と入力されたら、合計を表示して終わる

```
=== Northwind Lunch ===
curry: 7 dollars
ramen: 8 dollars
salad: 4 dollars
soup: 3 dollars
sandwich: 6 dollars
Order (or done): curry
curry: 7 dollars
Order (or done): salad
salad: 4 dollars
Order (or done): done
Total: 11 dollars
```

チェックは、2品・4品（1つはメニューにない品）・すぐに `done` の3通りの入力で動かします。すぐに `done` のときは `Total: 0 dollars` です。

### ステージ3（挑戦）：ピークの集計

`stage3.py` の `orders` は、ピークの5分間に入った注文の並びです。注文ごとに番号つきの札を表示し、最後に注文の数、売り上げ、カレーの数を表示してください。

```
No.1 curry 7 dollars
No.2 ramen 8 dollars
No.3 curry 7 dollars
No.4 soup 3 dollars
No.5 curry 7 dollars
Orders: 5
Sales: 32 dollars
curry: 3
```

番号も、くり返しの中で数えます。チェックは、`orders` を別の並びに変えて動かします。

## クリアしたら

ステージ2に合格すると、Yui のひとことが表示されます。

```
Yui: 何品頼まれても大丈夫。これでお昼のピークを乗り切れるよ。
```

**振り返り（紙に書いて出す）**

1. `for` と `while` は、それぞれどんなときに使う？
2. くり返しが止まらなくなったことはあった？ 原因は何だった？
