# 第3回 メニュー表（1） 教員メモ

学生向けの本文は `src/content/docs/python-book/chapter-03.md`、見本の答えは `answers/chapter-03/` にあります。

## 90分の流れ

| 時間 | 内容 |
| --- | --- |
| 10分 | 小テスト（第2回の内容。答えは `teacher-02.md`） |
| 20分 | 物語と説明（リスト、番号、`len`・`append`・`remove`、IndexError） |
| 50分 | 実習：ステージ1〜3 |
| 10分 | 振り返り |

## ねらい

for はまだ使いません。ステージ2で5行の `print` を書かせ、「1行ずつ書くのは大変」という感覚を残します。振り返りの問2も、そのための問いです。第7回の冒頭で、この感覚を思い出させます。

## チェックのしくみ

- ステージ1・2は、`menu`（と `new_item`）を別の5品に置き換えて、もう一度動かす。料理名を直接書くと不合格になる
- 置き換えるリストも5品なので、見出しの `(5 items)` を直接書いても通ってしまう。`len` を使うよう、机間指導で声をかける
- ステージ3は置き換えをしない（`remove("ramen")` の対象が決まっているため）

## つまずきやすいところ

- `menu[1]` で1番目を取ろうとして ramen が出る。表を指さして、番号と何番目のずれを確かめる
- `menu(0)` と丸かっこで書いて `TypeError: 'list' object is not callable` になる
- `"Now " + len(menu)` で `TypeError` になる。第2回の「数は f文字列で」に戻す
- ステージ3で、`menu[5]` を `menu[4]` に直して合格してもよい。`menu[-1]` なら、メニューが増えても最後を指し続けることを話す

## 第4回の冒頭で使う小テスト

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

**答え**

1. `coffee`（番号は0から）
2. `3`
3. 3つのリストの番号は 0〜2 で、3番はないから。最後を取り出すなら `menu[2]` か `menu[-1]`

## 合言葉

ステージ1は `fork`、ステージ2は `napkin`、ステージ3は `ladle`。
