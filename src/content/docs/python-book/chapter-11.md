---
title: "第11回 注文の記録"
description: "ファイルへの書き出しと読み込み、CSV を学びます。営業の記録と注文をファイルに残し、残した記録から売り上げを計算します。"
sidebar:
  order: 303
---

## この回で学ぶこと

- `open` と `with` で、ファイルに書き出したり、読み込んだりできる
- 表の形のデータ（CSV）を、`csv` の道具で書き出せる
- CSV を1行ずつ読み、売り上げを計算できる

## 小テスト

**問1** 次のコードを実行すると、何が表示されますか。

```python
def double(n):
    return n * 2


print(double(3) + 1)
```

**問2** 次のコードを実行すると、何が表示されますか。

```python
def double(n):
    print(n * 2)


result = double(3)
print(result)
```

**問3** 次の関数は、`total([3, 4])` で `7` を返すはずが、`3` を返します。なぜですか。

```python
def total(prices):
    result = 0
    for price in prices:
        result = result + price
        return result
```

## 物語：消えた売り上げ

「きのうの売り上げ、いくらだった？」

声をかけてきたのは Daiki だ。社内のサーバーや、毎日動いているしくみの面倒を見ている。運用担当、というらしい。

答えられなかった。プログラムは閉店のときに売り上げを表示する。でも、画面を閉じたら、それで終わりだ。

「だよね。プログラムの変数は、プログラムが終わると全部消える。だから運用では、大事なことはファイルに残すんだ」

Daiki は、表計算ソフトの画面を見せてくれた。名前、品名、値段。1行に1件ずつ並んでいる。

「CSV っていう形式。カンマで区切ったただの文字だから、どのソフトでも読める。注文をこれで残してくれたら、あとで何でも調べられる」

**今日の依頼**

> From: Daiki
>
> 件名：注文の記録
>
> 営業の記録と注文を、ファイルに残してください。注文は CSV で。残した記録から、売り上げを計算できるところまでお願いします。

## 説明：ファイルと CSV

### ファイルに書き出す

ファイルを開くには `open` を使います。`with` と組み合わせて、次の形で書きます。

```python
with open("log.txt", "w", encoding="utf-8") as file:
    file.write("Open: 11:30\n")
    file.write("Close: 14:00\n")
```

- `"log.txt"`：ファイルの名前。プログラムと同じフォルダにできる
- `"w"`：書き出す（write）。同じ名前のファイルがあれば、中身は消えて上書きされる
- `encoding="utf-8"`：文字の符号の形式。日本語も正しく扱えるように、いつも付けておく
- `as file`：開いたファイルを、変数 `file` で扱う

`with` の中（インデントした部分）が終わると、ファイルは自動で閉じられます。

`file.write(文字列)` は、文字列をファイルに書きます。`print` と違って、行の終わりを自動で付けません。`\n` は改行を表す記号で、行の終わりに付けます。

### ファイルを読み込む

`"w"` を付けずに開くと、読み込みになります。`file.read()` は、中身を全部、1つの文字列として返します。

```python
with open("log.txt", encoding="utf-8") as file:
    print(file.read())
```

```
Open: 11:30
Close: 14:00
```

ないファイルを開こうとすると、`FileNotFoundError` になります。

```
FileNotFoundError: [Errno 2] No such file or directory: 'day2.csv'
```

### Python に付いてくる道具を借りる：import

Python には、よく使う道具がたくさん付いてきます。使うときは、ファイルのいちばん上で `import 名前` と書いて借りてきます。CSV を扱う道具は `csv` です。

```python
import csv
```

道具の借り方と、自分で道具を作る方法は、第14回でくわしく扱います。

### リストの中のリスト

注文は「名前と品名」の組です。組をリストにして、それをさらにリストに並べられます。

```python
orders = [["Taro", "curry"], ["Aki", "soup"]]
for order in orders:
    print(order[0] + " ordered " + order[1])
```

```
Taro ordered curry
Aki ordered soup
```

`for` で取り出した `order` は `["Taro", "curry"]` のような2つのリストなので、`order[0]` が名前、`order[1]` が品名です。

### CSV に書き出す

```python
import csv

with open("orders.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["customer", "item", "price"])
    writer.writerow(["Taro", "curry", 7])
```

`csv.writer(file)` で書き出し係を作り、`writerow(リスト)` で1行を書きます。リストの中身が `,` で区切られて1行になります。できるファイルは次のとおりです。

```
customer,item,price
Taro,curry,7
```

CSV のときは、`open` に `newline=""` を付けます。付けないと、Windows で行の間に空の行が入ることがあります。

### CSV を読み込む

`csv.DictReader(file)` を `for` で回すと、1行目を見出しとして、2行目から1行ずつ辞書の形で取り出せます。

```python
import csv

with open("orders.csv", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        print(row["item"] + " " + row["price"])
```

```
curry 7
```

ファイルから読んだものは、いつも文字列です。`row["price"]` は `7` ではなく `"7"` なので、計算に使うときは `int(row["price"])` にします（第6回と同じです）。

### Misaki のメモ

- `"w"` で開くと、前の中身は消える。大事なファイルの名前で試さない
- ファイルの名前の打ち間違いに注意。読み込みで間違えると FileNotFoundError、書き出しで間違えると別の名前のファイルができる
- Colab では、左のフォルダのアイコンを押すと、できたファイルが見える。ターミナルの人は、エディターでファイルを開いて中身を確かめる
- `file.write` に数を渡すと `TypeError: write() argument must be str, not int`。f文字列にしてから渡す

## 実習：ステージ1〜3

### ステージ1：営業の記録

`stage1.py` の `open_time` と `close_time` を使って、次の2行を `log.txt` に書き出してください。書き出したら、`log.txt` を読み直して、中身を表示します。

```
Open: 11:30
Close: 14:00
```

チェックは、`log.txt` の中身と、画面の表示の両方を確かめます。

### ステージ2：注文を CSV に残す

`stage2.py` の `orders` には、名前と品名の組が4件入っています。これを `orders.csv` に書き出してください。1行目は見出し、2行目からが注文です。値段は `prices` から調べます。

```
customer,item,price
Taro,curry,7
Aki,soup,3
Taro,salad,4
Mio,ramen,8
```

書き出したら、画面に件数を表示します。件数は `len(orders)` で数えます。

```
Saved 4 orders.
```

チェックは、`orders` を別の注文に変えても動くかを確かめます。

### ステージ3（挑戦）：きのうの売り上げ

`day1.csv` は、きのうの注文の記録です（配られたファイルを、`stage3.py` と同じフォルダに置きます。Colab の人は、準備のセルで自動でできます）。これを読んで、注文の件数、売り上げ、ポイントの合計を表示してください。ポイントは、1件ごとに関数 `points` で計算して足します。

```
Orders: 6
Sales: 35 dollars
Points: 19
```

チェックは、`day1.csv` を別の日の記録に変えても動くかを確かめます（確かめたあと、元に戻します）。

## クリアしたら

ステージ2に合格すると、Daiki のひとことが表示されます。

```
Daiki: CSV なら、表計算ソフトでもそのまま開ける。これで毎日の注文が残せるよ。
```

**振り返り（紙に書いて出す）**

1. 変数に入れたものと、ファイルに書いたものは、何が違う？
2. 注文の記録が残ると、ほかにどんなことを調べられそう？
