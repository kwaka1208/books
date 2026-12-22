---
title: "第10回 最初のレビュー（2）"
description: "関数に値を渡す引数と、関数から値を返す戻り値を学びます。ポイントと合計の計算を関数にし、誰のレシートでも出せる部品を作ります。"
sidebar:
  order: 302
---

## この回で学ぶこと

- 引数で、関数に値を渡せる
- `return` で、関数から計算の結果を返せる
- `print` と `return` の違いを説明できる

## 小テスト

**問1** 次のコードを実行すると、何が表示されますか。

```python
def hello():
    print("Hello")


print("Start")
hello()
hello()
```

**問2** 次のコードを実行すると、何も表示されません。なぜですか。

```python
def hello():
    print("Hello")


hello
```

**問3** 次のコードは `NameError: name 'hello' is not defined` になります。どう直せばよいですか。

```python
hello()


def hello():
    print("Hello")
```

## 物語：レビューの続き

「この前の関数、ちゃんと使われてるね」

Haruto は、また画面をゆっくり動かした。今度止まったのは、ポイントの計算だった。

```python
points = points + round(price * 0.5) * count
```

「この `round(price * 0.5)`、何か所に書いた？」

数えてみると、第6回、第8回、それに試し営業のプログラム。少しずつ形を変えて、あちこちにある。

「ポイントのルールが『3分の1』に変わったら、全部探して直すことになるよね。それに、ここだけ見ても『これはポイントの計算だ』ってわからない」

Haruto はホワイトボードに箱を1つ描いた。左から矢印で「値段」が入り、右から矢印で「ポイント」が出てくる。

「値段を入れたらポイントが出てくる箱。そういう関数を作っておこう」

**今日の依頼**

> From: Haruto
>
> 件名：計算を関数に
>
> ポイントと合計の計算を、値を受け取って結果を返す関数にしてください。レシートの表示も、誰の注文でも使える関数にしてほしいです。

## 説明：引数と戻り値

### 引数：関数に値を渡す

`def` のかっこの中に変数の名前を書くと、呼び出すときに値を渡せます。この変数を**引数**といいます。

```python
def show_price(item):
    print(f"{item}: {prices[item]} dollars")


show_price("curry")
show_price("soup")
```

```
curry: 7 dollars
soup: 3 dollars
```

`show_price("curry")` と呼ぶと、関数の中では `item` に `"curry"` が入ります。引数は `,` で区切って、いくつでも作れます。

```python
def show_line(item, count):
    print(f"{item} x {count}")
```

### 戻り値：関数から結果を返す

関数の中で `return 値` と書くと、その値が呼び出したところに返されます。返される値を**戻り値**といいます。

```python
def points(price):
    return round(price * 0.5)


print(points(7))
print(points(8) + 1)
```

```
4
5
```

`points(7)` という呼び出しが、そのまま `4` という値に置きかわる、と考えるとわかりやすくなります。戻り値は、変数に入れたり、計算に使ったりできます。

`return` を実行すると、関数はそこで終わります。`return` より後ろの行は動きません。

### print と return は違う

`print` は画面に表示するだけで、値を返しません。`return` のない関数を呼ぶと、`None`（何もない、という意味の値）が返ります。

```python
def show_points(price):
    print(round(price * 0.5))


result = show_points(7)
print(result)
```

```
4
None
```

画面に `4` は出ましたが、`result` には何も入っていません。計算の結果を別の計算に使いたいときは、`return` で返します。

### 関数の中の変数

関数の中で作った変数は、その関数の中だけのものです。関数の外の同じ名前の変数とは別物になります。合計を数える関数は、次のように、関数の中で変数を作って、最後に返します。

```python
def total(order):
    result = 0
    for item in order:
        result = result + prices[item]
    return result
```

### 引数でよく出るエラー

引数のある関数を、値を渡さずに呼ぶと、`TypeError` になります。

```
    points()
    ~~~~~~^^
TypeError: points() missing 1 required positional argument: 'price'
```

「`points()` には、引数 `price` が1つ足りない」と言っています。

### Misaki のメモ

- 「表示する関数」と「計算して返す関数」を分けると、使い回しやすい。計算する関数の中では `print` しない
- `return` の位置に気をつける。`for` の中に `return` を書くと、1回目で関数が終わってしまう
- 関数がうまく動かないときは、決めた値で呼んで、戻り値を `print` してみる。`print(total(["curry"]))` が `7` なら、その関数は正しく動いている

## 実習：ステージ1〜3

### ステージ1：ポイントの関数

値段を受け取って、ポイント（`round(値段 * 0.5)`）を返す関数 `points` を作ってください。その関数を使って、品ごとのポイントを表示します。

```
curry: 4 points
ramen: 4 points
salad: 2 points
soup: 2 points
sandwich: 3 points
```

チェックは、`points(7)`・`points(8)` などを呼んで、戻り値が正しいかを確かめます。

### ステージ2：合計の関数

次の2つの関数を作ってください。どちらも、品名のリスト（注文）を受け取ります。

- `total(order)`：注文の合計の金額を返す
- `total_points(order)`：注文のポイントの合計を返す。関数 `points` を使う

```python
print(total(["curry", "soup"]))
print(total_points(["curry", "soup"]))
```

```
10
6
```

関数を作ったら、`stage2.py` の下の部分で、`order` の合計とポイントを表示します。

```
Total: 17 dollars
Points: 10
```

チェックは、空のリスト `[]` を含む、いくつかの注文で関数を呼びます。空の注文の合計は 0 です。

### ステージ3（挑戦）：レシート

名前と注文を受け取って、レシートを表示する関数 `show_receipt(name, order)` を作ってください。合計とポイントは、ステージ2の関数を使って計算します。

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

`stage3.py` のいちばん下の2行は、そのまま残します。

## クリアしたら

ステージ2に合格すると、Haruto のひとことが表示されます。

```
Haruto: 関数が関数を使ってる。小さな部品を組み合わせるのが、いい設計だよ。
```

**振り返り（紙に書いて出す）**

1. `print` と `return` の違いを、自分の言葉で説明すると？
2. ポイントのルールが変わったら、今日のプログラムのどこを直せばよい？
