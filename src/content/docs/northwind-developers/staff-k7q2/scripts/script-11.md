---
title: "第11回 進行台本"
pagefind: false
---

## 前提と目標

第11回のテーマは「リリースノート」です。物語の山場、Northwind Lunch v2.0 のリリースの日です。1コマ目は、動かなくなった厨房の表示ツール kitchen-display 3.0 を、CHANGELOG と移行ガイドを読んで動かします（quest-19）。2コマ目は、v2.0.0 の CHANGELOG を書き、貢献者の欄に自分の GitHub ID を載せます（quest-20）。最後に、現場で本物のリリースを作り、学習者を貢献者として載せます。

**前提**

- 1コマ90分×2コマ連続。休憩は2コマの間の10分
- 翻訳ツール・AI は第1回のルール（`script-01.md`・`docs/rubric.md`）のとおり：辞書としては使ってよい。全文を任せない。自分で説明できない文は出さない
- 毎回の流れ：前回のテスト → インプット → クエスト → 振り返り
- 第10回のあとに、チームのページの PR はマージ済み。現場の履歴に、学習者のコミットが入っている
- 振り返りで、教員が現場の Releases で「Generate release notes」を使ってリリースを作る。マージされた PR の作者が、貢献者として載る（README.md の「OSSとしての運営」）
- 書く回の英文は、授業中に教員が学習者の画面を見て、ルーブリックで評価する

**今日の到達目標**

1. CHANGELOG の Added・Changed・Deprecated・Removed・BREAKING を読み分けられる
2. 版番号（semver）の MAJOR・MINOR・PATCH の意味が分かる
3. CHANGELOG と移行ガイドを読んで、古い起動方法と設定を新しい版に合わせられる
4. コミットの一覧から、利用者に向けたリリースノートを英語で書ける

**台本の記号**

- 「」内は教員のセリフの例。言い回しは自由に変えてください
- 【投影】はスクリーンに映すもの、【学習者】は学習者の作業です

## 事前準備チェックリスト

**前日まで**

- [ ] `make check Q=19-20 CLASS=XXXX` で点検し、プレビューで2本とも自分で解いてみる
- [ ] チームのページの PR がマージされていることを確かめる（まだのものは、本名などがないことを確かめてマージする）
- [ ] 現場の Releases で、リリースの作り方を確かめる（タグは `v1.0.0`。2026-11-14 決定）。下書き（draft）で「Generate release notes」を押し、貢献者がどう載るかを見ておく。下書きは公開しないでおく
- [ ] インプットで見せる、実在の OSS の CHANGELOG を1つ選んでおく（Keep a Changelog の形のもの）
- [ ] 第10回の未クリアの学習者を `make clears CLASS=XXXX` で確かめる
- [ ] ヒントカード（`hints/quest-19.md`・`hints/quest-20.md`）を用意する
- [ ] 前回のテスト5問（`scripts/script-10.md` の最後）を用意する

**当日の授業開始前**

- [ ] `make publish Q=19-20 CLASS=XXXX` で quest-19・quest-20 を公開する
- [ ] 現場の Issue の一覧（`label:flag` で絞り込む）と、Releases を開いておく

## 1コマ目 読む「The Release Desk」

| 時刻 | 段階 | 内容 |
| --- | --- | --- |
| 0:00 | 前回のテスト | 5問と答え合わせ |
| 0:10 | インプット | CHANGELOG と semver |
| 0:20 | クエスト | Sync fork → quest-19 |
| 1:20 | 振り返り | 答え合わせと読み方の整理 |

### 0:00 前回のテスト（10分）

【投影】第11回の冒頭テスト5問（`scripts/script-10.md` の最後）

学習者は紙に書き、答え合わせはその場でします。点は記録しません。第5問（自分が書いたレビューコメントを説明する）は、何人かに読み上げてもらいます。

締めの一言：「先週、皆さんのチームのページがマージされました。今日は、いよいよ v2.0 のリリースの日です。」

### 0:10 インプット：CHANGELOG と semver（10分）

**CHANGELOG（6分）**

【投影】事前に選んだ実在の CHANGELOG と、quest-19 の README の「CHANGELOG の読み方」の表

- いちばん新しい版が上
- Added（新しい機能）、Changed（動きが変わった）、Deprecated（いずれ消える）、Removed（もうない）、Fixed（バグの修正）
- **BREAKING**：古いコマンドや設定が動かなくなるかもしれない
- 先に Deprecated になり、もっと新しい版で Removed になる。よい CHANGELOG には、代わりに何を使うかが書いてある

**semver（4分）**

【投影】

```
3 . 0 . 0
MAJOR . MINOR . PATCH
```

- PATCH：バグの修正だけ
- MINOR：新しい機能。古いものもそのまま動く
- MAJOR：互換性のない変更

その場で確かめる問い：「2.5.0 から 2.6.0 に上げた。古い設定は動く？ 2.6.0 から 3.0.0 なら？」

「警告（`DeprecationWarning`）は、プログラムを止めません。でも、いずれ動かなくなるという知らせです。」

### 0:20 クエスト：quest-19（60分）

【学習者】新しいクエストを受け取る（最初の3分は全員一緒に）

1. 自分の fork で **Sync fork** → **Update branch**
2. codespace で、リポジトリのいちばん上のフォルダに移り、`git pull`
3. `cd quest-19` → README を読む → `python display.py --fullscreen`

「勘でいじらないでください。何が変わったかは、CHANGELOG に書いてあります。スタート！」

【投影】現場の Issue の一覧（`label:flag` で絞り込む。`cleared` のラベルが付いていく様子）

ステージとつまずきどころ：

| ステージ | 答え | 手がかりの場所 | よくあるつまずき |
| --- | --- | --- | --- |
| 1 | signal | `--fullscreen` は 2.5.0 で Deprecated、3.0.0 で Removed。「Use `--mode full` instead」→ `python display.py --mode full` | `--mode` を付けずに起動し、小さい窓で「Not yet」と出る |
| 2 | bridge | `"beep": true` → `"sound": "on"`（Removed）、`"font"` → `"font_size"`（Changed・BREAKING。値は large のまま） | `beep` を消すだけで、音が鳴らなくなる（「同じ動きを保って」と言われる） |
| 3 | glider | `refresh` は Deprecated。MIGRATION.md：単位が秒からミリ秒に変わった → `"refresh_ms": 30000` | CHANGELOG だけ読んで `"refresh_ms": 30` にする（「0.03秒ごと」と言われる） |

教員の動き：

- 最初の10分は見て回るだけ。質問には「CHANGELOG のどの節に書いてあった？」と返す
- `display.json is broken` と出たら、カンマと引用符を確かめさせる。壊したら `git restore display.json`
- ステージ3で警告が消えたのに合格しない学習者には、「MIGRATION.md を読んだ？ 数字は同じ？」と聞く
- 1:10 の時点で半数がステージ2に届いていなければ、全体に「CHANGELOG の中を、設定の名前で検索しましょう」と伝える

### 1:20 振り返り（10分）

【投影】CHANGELOG の該当の行と、MIGRATION.md の単位の話

- ステージ1：「Removed の行には、代わりに何を使うかが書いてある。」
- ステージ2：「BREAKING は、名前が変わったという知らせ。値はそのまま。」
- ステージ3：「CHANGELOG は短い。詳しいことは移行ガイドにある。MAJOR の版を上げるときは、両方読む。」

【学習者】「ライブラリの版を上げる前に、読むもの」を1つ書いて提出

## 2コマ目 書く「The Release Notes」

1コマ目で、CHANGELOG のおかげで助かりました。2コマ目は、v2.0.0 の CHANGELOG を書きます。最後に、教員が現場で本物のリリースを作り、学習者の名前が貢献者として載るところを見せます。

| 時刻 | 段階 | 内容 |
| --- | --- | --- |
| 0:00 | 導入 | 最後の仕事 |
| 0:05 | インプット | コミットから CHANGELOG へ |
| 0:20 | クエスト | quest-20 |
| 1:05 | ワーク | 本物のリリースを作る（教員の実演） |
| 1:20 | 振り返り | 次回予告 |

### 0:00 導入（5分）

【投影】quest-20 の `commits.txt`

「利用者は、このコミットを1つずつ読みたいわけではありません。知りたいのは3つ。何が新しくなったか、何が直ったか、自分は何を変えなきゃいけないか。」

### 0:05 インプット：コミットから CHANGELOG へ（15分）

【投影】quest-20 の README の「コミットから CHANGELOG へ」の表

| コミットの type | 書く場所 |
| --- | --- |
| `feat:` | `### Added` |
| `fix:` | `### Fixed` |
| `feat!:`・`fix!:` | `### Changed` か `### Removed`。**BREAKING** |
| （あとで削除されるもの） | `### Deprecated` |
| `docs:`・`refactor:`・`test:`・`chore:` | 書かない |

「第1回から書いてきたコミットの型が、ここで役に立ちます。」

**利用者に向けて書く（5分）**

【投影】

| よくない | よい |
| --- | --- |
| `fix: round half up when giving points` | `Points are rounded half up. A 5-dollar lunch now gives 3 points.` |

「コミットメッセージは開発者向け、CHANGELOG は利用者向けです。利用者にとって何が変わったかを書きます。」

「この 5ドルで3ポイントの修正、覚えていますか？ 第8回に皆さんが直したポイントの謎です。」

### 0:20 クエスト：quest-20（45分）

ステージと、チェッカーが見ること：

| ステージ | 答え | 課題 | チェッカーが見ること |
| --- | --- | --- | --- |
| 1 | milestone | 日付と、Added・Fixed | 日付が YYYY-MM-DD か。Added に予約注文と points_per_dollar、Fixed に3つの修正があるか。利用者に見えない変更を書いていないか |
| 2 | credits | Changed・Removed（BREAKING）、Deprecated、Contributors | BREAKING が2つ、`points_rate` の Deprecated と代わり、`## Contributors` にコミットした4人全員と自分の ID（`python check.py --stage 2 YOUR-ID`） |

教員の動き：

- 見て回りながら、学習者の画面の `CHANGELOG.md` を読み、ルーブリックで評価を手元に記録する
- 「… のことは書かないでください」と出たら、そのコミットは利用者に見えない変更。「でも、それを作った人は、ちゃんと貢献者です」と、Contributors には入れるよう伝える
- Contributors に `@YOU` のまま書いている学習者には、自分の ID に変えさせる
- 「日付は … YYYY-MM-DD の形で」と出たら、`2026-12-01` のように書かせる

### 1:05 ワーク：本物のリリースを作る（15分）

【投影】現場の Releases

「Northwind の v2.0 は物語ですが、この現場は本物のオープンソースです。皆さんのチームのページは、もうマージされています。今から、本物のリリースを作ります。」

「番号は `v1.0.0` です。物語の v2.0 とは別の、この現場そのものの、初めてのリリースだからです。」

教員が実演します。

1. **Releases** → **Draft a new release**（事前に作った下書きがあれば、それを開く）
2. タグに `v1.0.0` と入れる（新しいタグとして作る）
3. **Generate release notes** を押す
4. 自動で書かれたリリースノートを読み上げる。マージされた PR の一覧と、貢献者が載っていることを見せる
5. 学習者に、自分の ID があるか確かめてもらう
6. **Publish release**

「2コマ目に書いた Contributors と同じものが、GitHub では自動で作られます。皆さんは、このプロジェクトの貢献者です。」

### 1:20 振り返り（10分）

- 「自分の名前が貢献者の欄にあるのを見て、どうでしたか？」と何人かに聞く
- 次回予告：「次回は技術ブログです。リリースの翌朝、小さな障害が起きます。」
- 次回の最初に小テストがあることを伝える

**評価の観点**（3段階のルーブリックで教員の手元に記録する。段階と記録のしかたは `docs/rubric.md`）

- 利用者に見える変更だけを選び、正しい節に分けているか
- 1行1行が、利用者にとって何が変わったかを書いているか
- BREAKING と Deprecated で、利用者が何をすればよいかが分かるか

## つまずき対応表

| 症状 | 原因 | 対応 |
| --- | --- | --- |
| `quest-19` のフォルダがない | Sync fork か `git pull` をしていない | 自分の fork で **Sync fork** → **Update branch**、codespace で `git pull` |
| `--fullscreen` が使えない | 3.0.0 で Removed | CHANGELOG の Removed の行を読ませる |
| 小さい窓で「Not yet」 | `--mode` を付けていない | `--mode full` |
| `display.json is broken` | JSON の書き方のまちがい | カンマと引用符。壊したら `git restore display.json` |
| 警告は消えたのに合格しない | `refresh_ms` の単位を変えていない | MIGRATION.md を読ませる |
| 「… のことは書かないでください」（quest-20） | 利用者に見えない変更を書いた | その行を消す。作った人は Contributors に入れる |
| Contributors で落ちる | コミットした人が足りない、`@YOU` のまま | `commits.txt` の `@name` を全部書き出させる |
| Release の貢献者に自分がいない | PR がまだマージされていない | 教員が PR の状態を確かめる |

## 授業後の作業と第12回冒頭テスト

**授業後の作業**

- [ ] `make clears CLASS=XXXX` で quest-19・quest-20 の未クリアの学習者を確かめる
- [ ] quest-20 の評価（ルーブリック）を記録しきれなかった学習者を控え、次の回の冒頭テストの時間に画面を見る（`docs/rubric.md`）
- [ ] Release の貢献者に載っていない学習者がいれば、理由（PR が未マージ、など）を確かめる

**第12回の冒頭テスト（5分・5問）**

1. CHANGELOG の Deprecated と Removed のちがいを日本語で書け。
2. 版が 2.6.0 から 3.0.0 に上がった。更新する前にすることは何か。
3. `DeprecationWarning` が出ても、プログラムは止まるか。
4. `docs:` や `test:` のコミットを CHANGELOG に書かないのはなぜか。
5. あなたが前回 `CHANGELOG.md` に書いた行を1つ書き、日本語で意味を説明せよ。

第5問は「自分で書いた英文は自分で説明できること」というルールの確認を兼ねています。
