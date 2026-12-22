---
title: "第13回 売れ筋レポート"
description: "辞書を使った集計を学び、1週間分の注文の記録から売れ筋のレポートを作ります。matplotlib で棒グラフも描きます。"
sidebar:
  order: 401
---

## この回で学ぶこと

- 辞書を使って、品ごとの数を数えられる
- 集計した結果から、いちばん多いものを見つけられる
- matplotlib で棒グラフを描き、画像に保存できる

## 小テスト

**問1** 次のコードで `abc` と入力すると、何が表示されますか。

```python
try:
    n = int(input("Number: "))
    print("OK")
except ValueError:
    print("NG")
print("End")
```

**問2** 次のコードを実行すると、どうなりますか。

```python
def double(n):
    return n * 2


assert double(3) == 6
assert double(0) == 1
print("All tests passed.")
```

**問3** `double` を確かめるテストに、`assert double(2) == 4` だけを書きました。`double` を `return n + 2` と間違えて書いても、このテストは通ってしまいます。どんなテストを足せば見つけられますか。

## 物語：何が売れている？

インターン最後の週が近づいてきた。

「Daiki から、1週間分の注文の記録をもらったんだ」

Haruka が、ファイルを1つ見せてくれた。`week.csv`。曜日、名前、品名、値段。31行ある。

「来月のメニューを決める会議で、何が売れてるかを見せたいんだ。……っていうと大げさだけど、表とグラフが1枚ずつあれば十分」

31行なら、指で数えられないこともない。でも、来月は1か月分になる。その次は、もっと増える。

「数えるのは、コンピューターに任せよう。人は、出てきた数字を見て考える係ね」

**今日の依頼**

> From: Haruka
>
> 件名：売れ筋レポート
>
> 1週間分の注文の記録から、品ごとの注文の数と売り上げ、いちばん売れた品を出してください。できれば、グラフもほしいです。

## 説明：集計とグラフ

### 辞書で数える

品ごとの数を数えるには、品名をキー、数を値にした辞書を使います。最初に全部の品を 0 にしておき、注文を1件見るたびに、その品の数を1つ増やします。

```python
prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}
orders = ["curry", "soup", "curry"]

counts = {}
for item in prices:
    counts[item] = 0
for item in orders:
    counts[item] = counts[item] + 1

print(counts)
```

```
{'curry': 2, 'ramen': 0, 'salad': 0, 'soup': 1, 'sandwich': 0}
```

第7回では、カレーの数だけを `curry` という変数で数えました。辞書を使うと、全部の品を一度に数えられます。

### いちばん多いものを見つける

いちばん多いものを見つけるには、「今までで一番の数」と「その品名」を変数に覚えておきます。1つずつ見て、今までより多ければ入れ替えます。

```python
best = ""
most = 0
for item in counts:
    if counts[item] > most:
        best = item
        most = counts[item]
print(f"Best: {best}")
```

```
Best: curry
```

### グラフを描く：matplotlib

グラフを描く道具 **matplotlib** は、Python に最初から付いてくる道具ではありません。

> **Colab の人**
>
> はじめから入っているので、そのまま使えます。

> **ターミナルの人**
>
> 次のコマンドで入れます（Windows は `python3` を `python` に読み替えます）。
>
> ```
> python3 -m pip install matplotlib
> ```

使うときは、次のように借りてきます。`as plt` は「長い名前を、このファイルの中では `plt` と短く呼ぶ」という意味です。

```python
import matplotlib.pyplot as plt
```

棒グラフは `plt.bar(横の名前のリスト, 高さのリスト)` で描き、`plt.savefig(ファイル名)` で画像に保存します。

```python
import matplotlib.pyplot as plt

names = ["curry", "ramen", "salad"]
numbers = [9, 6, 4]

plt.bar(names, numbers)
plt.title("Orders this week")
plt.xlabel("item")
plt.ylabel("orders")
plt.savefig("report.png")
```

保存した `report.png` は、Colab では左のフォルダのアイコンから、ターミナルの人はフォルダを開いて見られます。Colab では、最後に `plt.show()` を書くと、セルの下にもグラフが出ます。

辞書から、名前のリストと数のリストを作るには、空のリストに `append` で足していきます（第3回）。

```python
names = []
numbers = []
for item in counts:
    names.append(item)
    numbers.append(counts[item])
```

### Misaki のメモ

- グラフの文字は英語にする。日本語は、文字の形（フォント）の設定をしないと、四角い記号に化けることがある
- `No module named 'matplotlib'` と出たら、matplotlib が入っていない。上の手順で入れる
- 集計がおかしいときは、`print(counts)` で辞書の中身を見る

## 実習：ステージ1〜3

### ステージ1：数を数える

`stage1.py` の `orders` から、品ごとの注文の数を数えて、メニューの順に表示してください。注文がない品は 0 と表示します。

```
curry: 3
ramen: 1
salad: 0
soup: 2
sandwich: 0
```

チェックは、`orders` を別の注文に変えて動かします。

### ステージ2：1週間のレポート

`week.csv`（配られたファイルを、`stage2.py` と同じフォルダに置きます。Colab の人は、準備のセルで自動でできます）を読んで、次のレポートを表示してください。

```
=== Weekly report ===
curry: 9 orders, 63 dollars
ramen: 6 orders, 48 dollars
salad: 4 orders, 16 dollars
soup: 7 orders, 21 dollars
sandwich: 5 orders, 30 dollars
Total: 31 orders, 178 dollars
Best: curry
```

- 品ごとの行は、メニューの順。売り上げは、注文の数 × 値段
- `Total` は、全部の注文の数と売り上げ
- `Best` は、注文の数がいちばん多い品

チェックは、`week.csv` を別の週の記録に変えても動くかを確かめます（確かめたあと、元に戻します）。

### ステージ3（挑戦）：グラフにする

`week.csv` を読んで、品ごとの注文の数を棒グラフにし、`report.png` に保存してください。保存したら、`Saved: report.png` と表示します。

チェックは、`plt.bar` を使っているかと、`report.png` が画像としてできているかを確かめます。グラフの見た目は、自分の目で確かめましょう。

## クリアしたら

ステージ2に合格すると、Haruka のひとことが表示されます。

```
Haruka: カレーが一番なのは予想どおり。でもスープがこんなに出てるのは意外！
```

**振り返り（紙に書いて出す）**

1. レポートを見て、来月のメニューについて何か言えることはある？
2. 数えるのをプログラムに任せると、人は何をする係になる？
