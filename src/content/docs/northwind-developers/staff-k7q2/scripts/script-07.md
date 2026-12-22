---
title: "第7回 進行台本"
pagefind: false
---

## 前提と目標

第7回のテーマは「コードコメント」です。物語の後半の始まりで、Haruto が「来月、Northwind Lunch v2.0 を出す」と宣言します。新入社員は古いポイント計算のコードの担当になり、docstring とコメントを読みます（quest-11）。2コマ目は、docstring のない `menu.py` に docstring を書きます（quest-12）。

**前提**

- 1コマ90分×2コマ連続。休憩は2コマの間の10分
- 翻訳ツール・AI は第1回のルール（`script-01.md`・`docs/rubric.md`）のとおり：辞書としては使ってよい。全文を任せない。自分で説明できない文は出さない
- 毎回の流れ：前回のテスト → インプット → クエスト → 振り返り
- quest-11 ステージ1 で、第6回の「ポイントの謎」の原因（`round()`）がコードの `FIXME` として出てくる。直すのは第8回（quest-14）
- quest-11 では、チェック用スクリプトの `Edit this line` の下の行だけを直す。Python のコードを少し書く
- quest-12 のチェッカーはコードを実行せず、構文を調べて引数・`return`・`raise` を確かめる
- 書く回の英文は、授業中に教員が学習者の画面を見て、ルーブリックで評価する（学習者は第8回まで push しない）

**今日の到達目標**

1. docstring の Args・Returns・Raises を読み、関数を正しく呼べる
2. `TODO`・`FIXME`・`deprecated` の意味を知り、使ってよいものとよくないものを見分けられる
3. コメントとコードが食いちがうとき、コードを確かめられる
4. 動詞の原形で始まる1行目と、コードに合った Args・Returns・Raises を英語で書ける

**台本の記号**

- 「」内は教員のセリフの例。言い回しは自由に変えてください
- 【投影】はスクリーンに映すもの、【学習者】は学習者の作業です

## 事前準備チェックリスト

**前日まで**

- [ ] `make check Q=11-12 CLASS=XXXX` で点検し、プレビューで2本とも自分で解いてみる
- [ ] 第6回の未クリアの学習者を `make clears CLASS=XXXX` で確かめる
- [ ] ヒントカード（`hints/quest-11.md`・`hints/quest-12.md`）を用意する
- [ ] 前回のテスト5問（`scripts/script-06.md` の最後）を用意する
- [ ] インプットで見せる、実在のライブラリの docstring を1つ選んでおく（例：Python の標準ライブラリの関数を `python -m pydoc` で表示したもの）

**当日の授業開始前**

- [ ] `make publish Q=11-12 CLASS=XXXX` で quest-11・quest-12 を公開する
- [ ] 現場の Issue の一覧（`label:flag` で絞り込む）と Actions タブを開いておく

## 1コマ目 読む「The Code Notes」

| 時刻 | 段階 | 内容 |
| --- | --- | --- |
| 0:00 | 前回のテスト | 5問と答え合わせ |
| 0:10 | インプット | docstring と、コメントの特別な言葉 |
| 0:20 | クエスト | Sync fork → quest-11 |
| 1:20 | 振り返り | 答え合わせと読み方の整理 |

### 0:00 前回のテスト（10分）

【投影】第7回の冒頭テスト5問（`scripts/script-06.md` の最後）

学習者は紙に書き、答え合わせはその場でします。点は記録しません。第5問（自分が書いた質問のタイトルを説明する）は、何人かに読み上げてもらいます。

締めの一言：「ここまで、ツールやサイトの英語を読んできました。今日は、コードの中にある英語を読みます。」

### 0:10 インプット：コードの中の英語（10分）

**docstring（6分）**

【投影】quest-11 の README の「docstring の読み方」の例

「`def` のすぐ下の `"""` の中が docstring です。第4回に読んだドキュメントと、書いてあることは同じです。」

- 1行目：何をするか
- `Args:`：何を渡すか。`price (float): The price in dollars.` は「名前（型）：意味」
- `Returns:`：何が返ってくるか
- `Raises:`：起こしうるエラー

【投影】教員の codespace で `python -m pydoc json`（`Space` で進み、`q` で終わる）

「ファイルを開かなくても、`pydoc` で docstring を読めます。」

**コメントの特別な言葉（4分）**

【投影】quest-11 の README の「コメントのメモ」の表

| 言葉 | 意味 |
| --- | --- |
| `NOTE:` | 大事な情報 |
| `TODO:` | まだ終わっていない作業 |
| `FIXME:` | 分かっているバグ |
| `deprecated` | 古い。代わりに何を使うかが書いてある |

その場で確かめる問い：「`# TODO: Do not use this yet.` と書いてある関数を、使ってもいい？」

「もう1つ。コメントは、コンピューターがチェックしてくれません。コードを変えた人が、コメントを直し忘れることがあります。」

### 0:20 クエスト：quest-11（60分）

【学習者】新しいクエストを受け取る（最初の3分は全員一緒に）

1. 自分の fork で **Sync fork** → **Update branch**
2. codespace で、リポジトリのいちばん上のフォルダに移り、`git pull`
3. `cd quest-11` → README を読む → `python -m pydoc lunch_points`

「`lunch_points.py` は読むだけです。直すのは、チェック用スクリプトの `Edit this line` の下の行だけ。スタート！」

【投影】現場の Issue の一覧（`label:flag` で絞り込む。`cleared` のラベルが付いていく様子）

ステージとつまずきどころ：

| ステージ | 答え | 手がかりの場所 | よくあるつまずき |
| --- | --- | --- | --- |
| 1 | receipt | `points_for()` の Args の "in dollars, not in cents"。`price = 500` を `price = 5` に直す | 500 のまま実行して、250ポイントと出ても気づかない |
| 2 | ticket | `old_bonus()` の docstring の "use weekly_bonus() instead"。`weekly_bonus()` の Args で曜日は "three small letters"（`"fri"`） | `bonus_v2()`（`TODO: Do not use this yet`、`FIXME`）を使う。`"Friday"` と書いてボーナスが付かない |
| 3 | voucher | コメント2か所は「3」だが、コードの `MAX_ITEMS = 5`。5品の注文を作る | コメントを信じて3品で止まる |

教員の動き：

- 最初の10分は見て回るだけ。質問には「その関数の Args は何と言っている？」「そのコメントは本当？」と返す
- ステージ1で、5ドルのランチが2ポイントになることに気づいた学習者がいたら、「それが第6回のポイントの謎です。`FIXME` を探してみて」と返す
- ステージ2で `DeprecationWarning` が出たら、その行の続きを読ませる（README の「困ったとき」）
- ステージ3は、数を増やしながら試しても解ける。試して解いた学習者には、「コードのどこで決まっているか、見つけられる？」と聞く
- `Edit this line` より下を直してしまった学習者には、`git restore ファイル名` で戻させる
- 1:10 の時点で半数がステージ3に届いていなければ、全体に「コメントは本当のことを言っているでしょうか？ コードで確かめましょう」と伝える

### 1:20 振り返り（10分）

【投影】`points_for()` の docstring と `FIXME`、`old_bonus()` の docstring、`MAX_ITEMS` と古いコメント

- ステージ1：「docstring の単位を読む。dollars か cents かで、答えは100倍ちがう。」
- ステージ2：「deprecated の関数には、代わりが書いてある。TODO の付いた関数は、まだ使わない。」
- ステージ3：「コメントとコードが食いちがったら、本当のことを言うのはコードです。」
- 「`FIXME: ... See issue #52`。ポイントの謎のバグには、もう Issue があります。第8回に、皆さんがこれを直します。」

【学習者】「コードのコメントを読むときに、気をつけること」を1つ書いて提出

## 2コマ目 書く「The Docstring Desk」

1コマ目で docstring に助けられました。2コマ目は、docstring のない `menu.py` に書く側に回ります。チェッカーは構文から引数・`return`・`raise` を調べるので、書いた節がコードと合っていないと指摘されます。

| 時刻 | 段階 | 内容 |
| --- | --- | --- |
| 0:00 | 導入 | docstring のない関数 |
| 0:05 | インプット | 1行目の書き方、Args・Returns・Raises |
| 0:20 | クエスト | quest-12 |
| 1:05 | ワーク | 班で docstring を読み合う |
| 1:20 | 振り返り | よい docstring の紹介と次回予告 |

### 0:00 導入（5分）

【投影】教員の codespace で `python -m pydoc menu`（docstring がないので、関数の名前しか出ない）

「1コマ目の `lunch_points` と比べてください。この関数に何を渡せばいいか、分かりますか？」

### 0:05 インプット：docstring の書き方（15分）

【投影】quest-12 の README の `add_points()` の docstring

**1行目（7分）**

1. 短い1文。最後は `.`
2. **原形**の動詞で始める：`Return`、`Add`、`Show`、`Find`
3. その後ろに空の行

「第1回のコミットメッセージと同じ考え方です。『この関数を呼ぶと、こうする』という命令の形です。」

【投影】

| よくない | よい |
| --- | --- |
| `Returns the price.` | `Return the price.` |
| `This function adds points.` | `Add points to a score.` |
| `return the price` | `Return the price.` |

「第4回に書いた関数のページの要約は `Returns ...` でもよかったのに、docstring は `Return ...`。docstring には、原形で書くという慣習（PEP 257）があります。」

**節（8分）**

| 節 | 書くとき | 書き方 |
| --- | --- | --- |
| `Args:` | 引数があるとき | 引数1つごとに `name (type): what it is.` |
| `Returns:` | 値を返すとき | `type: what it is.` |
| `Raises:` | エラーを `raise` するとき | `ErrorName: when it happens.` |

「必要な節だけを書きます。何も返さない関数に `Returns:` は書きません。コードを読んで、関数ごとに3つ問いかけましょう。引数は何？ 値を `return` する？ エラーを `raise` する？」

### 0:20 クエスト：quest-12（45分）

ステージと、チェッカーが見ること：

| ステージ | 答え | 課題 | チェッカーが見ること |
| --- | --- | --- | --- |
| 1 | summary | 3つの関数に、1行目だけの docstring | 大文字の原形の動詞で始まるか、`.` で終わるか、72字以内か、2行目が空行か |
| 2 | signature | 必要な節を書き足す | `total_price`：Args（`items`・`tax_rate`）と Returns。`find_item`：Args・Returns・Raises（`KeyError`）。`print_menu`：要約だけ（Args や Returns を書くと指摘される） |

教員の動き：

- 見て回りながら、学習者の画面の `menu.py` を読み、ルーブリックで評価を手元に記録する
- `IndentationError` は、docstring の行の先頭の空白が足りない
- 「動詞は原形にしてください」と出たら、`Returns` → `Return`
- 型は想像で書かず、Python で関数を試して確かめさせる（`total_price` や `find_item` が返すのは整数か、小数か）
- `print_menu` に `Returns:` を書いて指摘された学習者には、「この関数は値を返している？ 表示しているだけ？」と返す

### 1:05 ワーク：班で docstring を読み合う（15分）

【学習者】班の人の `menu.py` を `python -m pydoc menu` で表示し、docstring だけを読んで関数を呼んでみる

1. docstring だけで、正しく呼べたか
2. 型と意味が、関数の本当の動きと合っているか
3. どんなときにエラーになるかが分かるか

### 1:20 振り返り（10分）

【投影】よい docstring（本人の了解を得て）

- よい docstring を2〜3つ紹介し、どこがよいかを一言ずつ説明する
- 「1コマ目では、古いコメントにだまされそうになりました。コードを変えたら、docstring も一緒に直す。次の人のためです。」
- 次回予告：「次回はプルリクエストです。そして、ポイントの謎を直して、本物のプルリクエストを出します。」
- 次回の最初に小テストがあることを伝える

**評価の観点**（3段階のルーブリックで教員の手元に記録する。段階と記録のしかたは `docs/rubric.md`）

- 1行目が、原形の動詞で、関数の働きを短く言えているか
- Args・Returns・Raises が、コードの本当の動き（型、エラーの条件）と合っているか
- 不要な節を書いていないか

## つまずき対応表

| 症状 | 原因 | 対応 |
| --- | --- | --- |
| `quest-11` のフォルダがない | Sync fork か `git pull` をしていない | 自分の fork で **Sync fork** → **Update branch**、codespace で `git pull` |
| `pydoc` の表示から抜けられない | ページャーが開いている | `q` で終了 |
| `DeprecationWarning` | 古い関数を使っている | その行の続きを読ませる。代わりの関数が書いてある |
| `NameError: name '...' is not defined` | 関数の名前のつづりちがい | `lunch_points.py` から写させる |
| ボーナスが付かない | 曜日を `"Friday"` と書いている | `weekly_bonus()` の Args を読ませる |
| `Edit this line` より下を直した | 編集してよい場所を読んでいない | `git restore ファイル名` で戻させる |
| `IndentationError`（quest-12） | docstring の行の空白が足りない | 関数の中のコードと同じ4つの空白 |
| 「動詞は原形にしてください」 | `Returns` などで始めている | `Return` にする |

## 授業後の作業と第8回冒頭テスト

**授業後の作業**

- [ ] `make clears CLASS=XXXX` で quest-11・quest-12 の未クリアの学習者を確かめ、次回までに対応を促す
- [ ] quest-12 の評価（ルーブリック）を記録しきれなかった学習者を控え、次の回の冒頭テストの時間に画面を見る（`docs/rubric.md`）
- [ ] 第8回の準備を始める（`scripts/script-08.md` の事前準備。現場の Issue Form と PR Check が動くことを確かめる）

**第8回の冒頭テスト（5分・5問）**

1. docstring の `Args:` には何が書いてあるか。
2. `FIXME:` と `TODO:` のちがいを日本語で書け。
3. `This function is deprecated. Use weekly_bonus() instead.` の意味を日本語で書け。
4. コメントとコードが食いちがうとき、どちらを信じるか。
5. あなたが前回 `menu.py` に書いた docstring の1行目を1つ書き、日本語で意味を説明せよ。

第5問は「自分で書いた英文は自分で説明できること」というルールの確認を兼ねています。
