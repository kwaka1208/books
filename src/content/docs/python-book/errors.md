---
title: "つまずき辞典"
description: "この本で出てくるエラーメッセージを、最後の行の言葉から引ける辞典です。よくある原因と、直し方の手がかりをまとめています。"
sidebar:
  order: 901
---

エラーが出たら、まず**最後の行**を見ます。最後の行のいちばん前にある言葉（`SyntaxError`、`NameError` など）で、下の表を引きます。次に `line` の数字で、何行目かを確かめます。

エラーの細かい形は、Python の版によって少し違います。最後の行の言葉は同じです。

## 書き方の間違い（動かす前に見つかるもの）

`SyntaxError` と `IndentationError` は、プログラムを動かし始める前に見つかります。そのため、上の行にほかの間違いがあっても、先にこちらが出ます（第1回）。

| 最後の行 | よくある原因 | 出てくる回 |
| --- | --- | --- |
| `SyntaxError: unterminated string literal` | 文字列を閉じる `"` がない | 第1回 |
| `SyntaxError: invalid character '）' (U+FF09)` | 全角の記号が混ざっている。`'` で囲まれて表示された記号を、半角で打ち直す | 第1回 |
| `SyntaxError: invalid non-printable character U+3000` | 全角のスペースが混ざっている | 第5回 |
| `SyntaxError: expected ':'` | `if`・`elif`・`else`・`for`・`while`・`def` の行の最後に `:` がない | 第5回・第7回・第9回 |
| `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?` | 比べるところに `=` を1つだけ書いた。`==` にする | 第5回 |
| `SyntaxError: invalid syntax. Perhaps you forgot a comma?` | リストや辞書の `,` を忘れた | 第4回 |
| `SyntaxError: '(' was never closed` | かっこを閉じていない。`int(input(...))` の最後の `)` を数える | 第6回 |
| `SyntaxError: expected 'except' or 'finally' block` | `try:` のあとに `except` がない | 第12回 |
| `IndentationError: expected an indented block after ...` | `if` や `for` の下の行に、インデントがない | 第5回 |
| `IndentationError: unexpected indent` | いらないところに、行頭のスペースがある | 第1回・第5回 |

## 動かしている途中のエラー

| 最後の行 | よくある原因 | 出てくる回 |
| --- | --- | --- |
| `NameError: name '...' is not defined` | 名前の打ち間違い（`Print`、`todya`）。文字列の `"` の付け忘れ。変数や関数を、使う行より下で作っている | 第1回・第2回・第9回 |
| `TypeError: can only concatenate str (not "int") to str` | 文字列に数を `+` でつなげた。f文字列にする | 第6回 |
| `TypeError: 'list' object is not callable` | リストから取り出すのに `menu(0)` と丸かっこを使った。`menu[0]` にする | 第3回 |
| `TypeError: ...() missing 1 required positional argument: '...'` | 引数のある関数を、値を渡さずに呼んだ | 第10回 |
| `TypeError: write() argument must be str, not int` | `file.write` に数を渡した。f文字列にしてから渡す | 第11回 |
| `IndexError: list index out of range` | リストにない番号を指定した。番号は 0 から、最後は `len(リスト) - 1` か `-1` | 第3回 |
| `KeyError: '...'` | 辞書にないキーを指定した。大文字と小文字、綴りを見比べる | 第4回 |
| `ValueError: invalid literal for int() with base 10: '...'` | 数として読めない文字列を `int` に渡した。`try` と `except` で受け止める | 第6回・第12回 |
| `ValueError: list.remove(x): x not in list` | リストにない値を `remove` しようとした | 第3回 |
| `UnboundLocalError: cannot access local variable '...'` | 関数の中で、外の変数を書き換えようとした。引数と `return` を使う | 第9回・第10回 |
| `FileNotFoundError: [Errno 2] No such file or directory: '...'` | ファイルの名前の打ち間違い。または、同じフォルダに置いていない | 第11回 |
| `ModuleNotFoundError: No module named '...'` | `import` するファイルの名前の打ち間違い。同じフォルダにない。matplotlib のときは、入れていない | 第13回・第14回 |
| `AttributeError: module '...' has no attribute '...'` | モジュールの中に、その関数や変数がない。移し忘れか、保存し忘れ | 第14回 |
| `AssertionError` | `assert` の条件が成り立たなかった。関数が間違っているか、テストの「正しい値」が間違っている | 第12回 |

## エラーは出ないのに、おかしいとき

| 様子 | よくある原因 | 出てくる回 |
| --- | --- | --- |
| 何も表示されない | 関数を `show_line` と書いて、`()` を付けていない。または、ファイルを保存していない | 第9回 |
| `Total: 2222222 dollars` のように、数がくり返される | `input` の答えを `int` にせずにかけ算した | 第6回 |
| `None` と表示される | 関数が `return` で値を返していない | 第10回 |
| `today` という文字がそのまま出る | 変数を `"` で囲んでしまった | 第2回 |
| 2人目の合計に、1人目の分が残っている | 合計を 0 に戻す行の場所が違う | 第8回 |
| 同じ行がずっと流れて止まらない | `while` の中で、条件に使う変数が変わっていない（最後の `input` を忘れた） | 第7回 |

## チェックが出すメッセージ

| メッセージ | 意味 |
| --- | --- |
| まだ何も表示されていません | `print` がないか、ファイルを保存していない |
| ○行目が違います | 期待した行と実際の行を並べて見比べる。「左から○文字目」の場所を見る |
| ○○ を △△ に変えて動かすと、表示が合いません | 変数を使わずに、文字や数を直接書いている |
| 決めた入力を使い切っても、まだ入力を待っています | `input` の回数が多すぎるか、くり返しが終わらない |
| 10秒たっても終わりませんでした／表示が多すぎるので、途中で止めました | 止まらないくり返しになっている（第7回） |
