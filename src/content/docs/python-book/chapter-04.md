---
title: "第4回 メニュー表（2）"
description: "辞書を学び、品名と値段を結びつけます。品名から値段を調べる値段表を作り、メニューの追加と値上げを扱います。"
sidebar:
  order: 104
---

## この回で学ぶこと

- 辞書を使って、名前と値を組にして持てる
- 名前（キー）を指定して、値を取り出せる
- 辞書に組を加えたり、値を書き換えたりできる

## 小テスト

**問1** 次のコードを実行すると、何が表示されますか。

```python
menu = ["tea", "coffee", "juice"]
print(menu[1])
```

**問2** 次のコードを実行すると、何が表示されますか。

```python
menu = ["tea", "coffee"]
menu.append("juice")
print(len(menu))
```

**問3** 次のコードは `IndexError: list index out of range` になります。なぜですか。

```python
menu = ["tea", "coffee", "juice"]
print(menu[3])
```

## 物語：値段はどこに書く？

前回のメニュー表は、食堂の入り口に貼られた。

「評判いいよ。でも、値段も載せてほしいって」

Haruka が、食堂の担当の人からのメモを見せてくれた。カレー7ドル、ラーメン8ドル、サラダ4ドル、スープ3ドル、サンドイッチ6ドル。

値段のリストをもう1つ作ればいいだろうか。`menu[0]` がカレーで、値段のリストの `[0]` が7ドル。……並び順がずれたら、全部の値段がずれる。

「品名と値段を、くっつけたまま持てたらいいよね。『curry と言えば 7』みたいに」

**今日の依頼**

> From: Haruka
>
> 件名：値段表
>
> メニュー表に、値段を載せてください。値段はよく変わるので、1か所を直せば全部に反映される形にしてほしいです。

## 説明：辞書

### 名前と値を組にする

`{ }` の中に `名前: 値` の組を `,` で区切って並べたものを**辞書**といいます。組の左側を**キー**と呼びます。

```python
prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}
```

Northwind の食堂では、値段をドルで表示しています。この本でも、値段はドルで書きます。

### キーで値を取り出す

リストは番号で取り出しました。辞書は、キーで取り出します。

```python
prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}
price = prices["curry"]
print(f"curry: {price} dollars")
```

```
curry: 7 dollars
```

キーを変数に入れておいて、`prices[item]` のように書くこともできます。

```python
item = "soup"
print(f"{item}: {prices[item]} dollars")
```

```
soup: 3 dollars
```

### 加える・書き換える

`辞書[キー] = 値` と書くと、そのキーがなければ組が加わり、あれば値が書き換わります。`len` で組の数を数えられます。

```python
prices = {"curry": 7, "ramen": 8}
prices["udon"] = 6
prices["curry"] = 9
print(prices)
print(len(prices))
```

```
{'curry': 9, 'ramen': 8, 'udon': 6}
3
```

### 辞書でよく出るエラー

ないキーを指定すると、`KeyError` になります。最後の行には、見つからなかったキーが出ます。

```
    price = prices[item]
            ~~~~~~^^^^^^
KeyError: 'Curry'
```

辞書のキーは、大文字と小文字を区別します。`"Curry"` と `"curry"` は別のキーです。

組と組の間の `,` を忘れると、`SyntaxError` になります。

```
    prices = {"curry": 7 "ramen": 8}
                       ^^^^^^^^^
SyntaxError: invalid syntax. Perhaps you forgot a comma?
```

### Misaki のメモ

- リストは `[ ]`、辞書は `{ }`。取り出すときは、どちらも `[ ]`
- 辞書の `:` の左がキー、右が値。キーは `"` で囲む。値段は数なので囲まない
- `KeyError` が出たら、最後の行のキーと、辞書の中のキーを1文字ずつ見比べる
- `"Curry"` は `"curry"` と別物。この先、注文を受けるときにも効いてくる

## 実習：ステージ1〜3

### ステージ1：値段を調べる

`stage1.py` の辞書 `prices` から、curry と soup の値段を取り出して、次のように表示してください。

```
curry: 7 dollars
soup: 3 dollars
```

チェックは、`prices` の値段を変えて動かします。値段の数を直接書かずに、`prices` から取り出してください。

### ステージ2：値段表

`stage2.py` には、メニューの並び `menu`、値段の辞書 `prices`、新しく加えるメニュー `new_item` とその値段 `new_price` が書いてあります。次の表示をするプログラムを書いてください。

```
=== Price list ===
curry: 7 dollars
ramen: 8 dollars
salad: 4 dollars
soup: 3 dollars
sandwich: 6 dollars
Added: udon (6 dollars)
Now 6 items
```

- 値段表は、`menu` の順に並べる
- `new_item` と `new_price` の組を `prices` に加え、加えたことを表示する
- 最後の行の数は、`len(prices)` で数える

ヒント：`item = menu[0]` のように、まずリストから品名を取り出します。その品名をキーにして、`prices[item]` で値段を調べます。

### ステージ3（挑戦）：名前が違う

`stage3.py` は、カレーの値段を表示しようとして、エラーで止まります。エラーの最後の行を読んで直してください。

直したら、その下に、soup の値上げ（3ドル→4ドル）を足します。値上げする前の値段を変数に入れておいてから、辞書の値を書き換えます。最後に、辞書の組の数を表示します。

```
curry: 7 dollars
soup: 3 -> 4 dollars
Items: 5
```

組の数が 6 になったら、どこかで新しいキーを作っています。

## クリアしたら

ステージ2に合格すると、Haruka のひとことが表示されます。

```
Haruka: 値段が変わっても、上の1行を直せばいいんだ。助かる。
```

**振り返り（紙に書いて出す）**

1. リストと辞書は、それぞれどんなときに使うとよい？
2. ステージ2で、同じような行を何回書いた？ 100品あったらどうなる？
