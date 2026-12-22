---
title: "クエスト計画（quest-01〜quest-24）"
pagefind: false
---

## 2026-11-12 方針変更：自分のゲームをやめる

書くクエストの Part 3（自分のゲームのファイル）と、ゲームのひな型・`inbox/`・本部の「Register Your Game」をなくした。Part 1・2 が会社の本物の仕事なのに、Part 3 だけが物語の外の研修の宿題になり、山場が下がっていたため。

- 書くクエストは **2ステージ**（02・04・06・08・10・12・16・20・22・24）
- **quest-14 ステージ3**：現場（Northwind のリポジトリ）に Issue を立て、`team/YOUR-ID.md`（チームのページ）を足す本物の PR を fork から出す。マージはしない
- **quest-18 ステージ3**：班の人の、そのチームのページの PR に GitHub で本物のレビューを付ける。レビューのあと教員がマージする
- **第14・15回**：来月の新人のための小さなクエストを `welcome/YOUR-ID/` に作り（英語の README、答えは単語1つ）、班の人が README だけで解いて Issue を送る。第15回は届いた Issue に PR で答え、発表する。学習者向けの手順は `templates/quests/welcome/README.md`
- 同日、ランキングと点数をやめた（競わせる意図はない）。本部には正解したフラグの記録だけが残る。参加登録の Team（班）もなくした。班は教員が授業で伝える
- 第1回の書く授業のコミットは、Codespaces の中の練習用リポジトリ（fork の外）で行う（`scripts/script-01.md`）

2026-11-13：書くクエストの「Part」を「ステージ」と呼ぶことにした（読むクエストと同じ言葉。チェッカーも `python check.py --stage N`）。

以下の節には、この変更より前の記述（Part 3、ゲーム）が残っている。「パート」「Part」は、今の「ステージ」のこと。

## 2026-11-11 方針変更（quest-07 以降に適用）

学習者にとって難しいという声を受け、****quest-00 以降すべて**を次の2点で見直す（2026-11-11 の追加指示で 00〜06 も作り直した）。

1. **モチーフを中世から IT 企業へ**（00〜06 も作り直し済み）：学習者は新入社員として、架空のソフトウェア会社 **Northwind** で働く。先輩の **Misaki** が各部署を案内する。ギルド、鍛冶場、神託などの中世の言い換えはやめ、現場の英文（Issue、PR、CHANGELOG など）をそのまま題材にする。ただし、本部・リポジトリの名前（Guild HQ など）は変えない
   - **登場人物の名前は日本人の名前（ローマ字）にする**。案内役は Misaki。Issue や PR の発言者も `@tomoki-s`、`@yui-dev`、`@daiki-ops`、`@kaito-m`、`@haruka-m` のように日本人の名前で書く（学習者が読みやすく、実在の人と取り違えない程度の名前にする）。quest-00〜06 も作り直した（Mira・Bram は Misaki たちに替えた）
2. **1クエスト3ステージ**：読むクエストは「基本 → 応用 → 手を動かす」の3つ。書くクエストは Part 1・2（2026-11-12 から。Part 3 は quest-14・18 だけ）。1ステージの作業は15〜20分に収める（書くクエストは2ステージで45分）
   - 答えは単語1つ。読めば抜ける程度の罠（古い情報、間違った提案）は残すが、**1ステージに罠は1つまで**
   - 下の「読むクエスト」「書くクエスト」の節にある旧案の4〜5ステージは、3つに絞って作る（作成済みの 01〜06 は旧方式のまま）

以下は旧案。**00〜08 は作り直し後の内容が `hints/clear/quest-XX.md` にある**（旧案の 01〜06 の節は古い）。クエスト名とモチーフ（The Notice Board など）は次の対応で読み替える。

- 作成日：2026-10-14（同日、24本・読み書き半々・1本60分に改訂）
- 更新日：2026-10-25（作成済みのクエスト 01〜06 の内容に合わせた）
- 作成状況：**2026-11-11 に 00〜24 の全25本を新方針で作成した**（全本、通しプレイと解説の表示を確認）（未公開。旧版の 01・02 は公開済みなので、再公開は `--force`。依頼者に確認してから）
- 第2〜13回に2本ずつ。**奇数番＝読むクエスト、偶数番＝書くクエスト**（12本ずつで50%）。どちらも必修
- 第k回の読むクエストは quest-(2k-3)、書くクエストは quest-(2k-2)
- 第14回・第15回はクエストなし（新人のためのクエストを作り、解き合う。英文はルーブリックで評価する）

## 時間と授業の形

- 各コマ90分。進行台本（`scripts/`）の形を正とする（2026-11-14）
  - 読むコマ（1コマ目）＝ 前回のテスト10分 ＋ インプット10分 ＋ クエスト60分 ＋ 振り返り10分
  - 書くコマ（2コマ目）＝ 導入5分 ＋ インプット15分 ＋ クエスト45分 ＋ 班で読み合う15分 ＋ 振り返り10分
  - 回によって変える：第8・10回はステージ3の時間を取る（通しリハーサルの計測のあとで見直す）、第9回は中間のまとめ、第11回は本物のリリースの実演、第12回は書く時間を長くする
- 1コマ目で読むクエスト、2コマ目で書くクエストを解く
- 授業中に終わらなかった分は授業後に解いてもよい（早解きボーナスは廃止した。提出の順番で点は変わらない）
- 中間ボス（quest-15・16）は教室で時間を区切る。エンジンにタイマーは足さない
- **第2回のインプットで `git add`・`git commit` を教える**。読みの quest-01 Stage 3（マージ衝突）で add と commit を使うため。第1回の書く授業で、練習用のリポジトリで add と commit を一度体験している。`git push` は説明だけにする（fork の main に push すると第8回の PR に余計なコミットが混ざるため。2026-11-13）

## 方針

- 学習者向けの文は「読む文書は英語、進行の説明は日本語」（2026-11-12）。クエストの README の物語・手順・困ったとき、問題文、ヒントカード、チェッカーの表示は日本語。題材のファイルと同僚からの依頼は英語。詳しくは CLAUDE.md の「書き方」
- 出題エンジン `engine/quest.py` は変えない。各回の仕掛けはクエストのフォルダに置く（`publish_quest.py` がフォルダごとコピーする）
- 選択式の問いは避ける（エンジンは何度でも答え直せるので総当たりできる）。2026-11-11 のレビューで、2〜4択になっていた quest-13・17・19・21 のステージを作り直した。読んだ内容をもとに直したり実行したりして、出てきた単語を答えにする
- 読むクエストは4〜5ステージ。前半は基本、後半は同じジャンルの別の英文で応用（git など）
- 書くクエストは3〜4パート。1パート＝1ステージ。チェッカーに通すと単語が出て、それが答えになる。チェッカーの指摘は日本語で返し、書き直しを前提にする（2026-11-12 から。学習者が書く英文そのものは英語）
- チェッカーが見られるのは形式だけ。英文の質はルーブリックで評価する
- チェッカーの合格の単語は、`grep` で見つからない程度に軽く符号化する（読み解けば抜けるが、割り切る）
- git を使う仕掛けは、準備用スクリプトがその場で練習用のリポジトリを作る。Windows のローカル環境（改行コード、日本語を含むパス）でも確認する
- 世界観・登場人物・物語の流れは `docs/story_ja.md`（英語版は `docs/story.md`）。日本語版を正本とし、直すときは英語版もそろえる
- 物語は README の冒頭に数行だけ。会社の設定は、現場の英文が自然に出てくる理由にとどめる
- 現場の名前は、クエストの文に直接書かず、`__QUESTS_NAME__` などのプレースホルダーで書く（README.md の「最初に一度」参照）。2026-11-20 に本部をなくし、参加登録とフラグの提出も現場の Issue で受け付けるようにした
- 回をつなぐ糸は、ポイント計算の1本だけにする。糸を増やすと、休んだ学習者が話についてこられなくなる。糸は物語の上だけにとどめ、答えは前のクエストの答えに依存させない（Misaki などの名前を使うのはよい）
- 第11回の山場（CHANGELOG の貢献者の欄に自分の ID が載る）は、現場のリリースで実際に学習者を貢献者として載せる活動（第11回の OSS 要素）と重ねる（Northwind の新入社員、案内役 Misaki）
- 1本ごとに `quests/quest-XX/`、`answers/quest-XX.txt`、`hints/quest-XX.md`、`hints/clear/quest-XX.md`、`explanations/quest-XX.md`（クリア後に表示する日本語の解説）をそろえ、通しプレイでフラグを確認する
- 作る順番：授業の順に、読むクエストと書くクエストの組で作り、1組ずつ確認してもらう

## 点数

- 2026-11-12 にランキングと点数をやめた。以前は、クリア30点、ヒント -5点、マージされた PR 60点だった

## 一覧

| 回 | ジャンル | 読む（奇数） | 書く（偶数） |
|---|---|---|---|
| 2 | エラーメッセージ | 01 The Broken Build：Python の Traceback、JSON の構文エラー、git のマージ衝突（作成済み） | 02 The Kind Error：エラーメッセージを書く |
| 3 | `--help` | 03 The Strict Server：argparse の CLI、隠しオプション、`git log` の option で履歴を探す | 04 The Clear Help：help テキストを書く |
| 4 | 公式ドキュメント | 05 The Docs Room：docs.python.org、架空ライブラリのドキュメント（v1・v2） | 06 The Docs Writer：関数の説明ページを書く |
| 5 | Issue | 07 The Support Desk：長いスレッドの結論、ラベルで絞り込んで再現 | 08 The Bug Report：バグ報告を書く |
| 6 | Q&Aサイト | 09 The Help Forum：4本の回答から選ぶ、duplicate をたどる | 10 The Good Question：質問を書く |
| 7 | コードコメント | 11 The Code Notes：docstring と `pydoc`、食い違うコメント | 12 The Docstring Desk：docstring を書く |
| 8 | Pull Request | 13 The Review Board：PR の説明と diff、バグを入れたコミット | 14 The Proposal：PR のタイトルと説明を書く |
| 9 | 中間ボス | 15 Sprint Review I：第2〜8回の読みの混合 | 16 Sprint Review II：第2〜8回の書きの混合 |
| 10 | コードレビュー | 17 The Review Room：指摘の重さの読み分け、blocking だけを当てる | 18 The Reviewer：レビューコメントを書く |
| 11 | リリースノート | 19 The Release Desk：CHANGELOG、`DeprecationWarning` | 20 The Release Notes：CHANGELOG を書く |
| 12 | 技術ブログ | 21 The Postmortem Room：devlog、ポストモーテム | 22 The Devlog：devlog を書く |
| 13 | 仕様書 | 23 The Spec Room：MUST 違反の実装、仕様どおりのファイルを作る | 24 The Spec Writer：仕様を書く |

## 読むクエスト

### quest-01 The Broken Build（エラーメッセージ）

`python forge.py` を実行すると Traceback が出る。

1. 止まった原因のエラー名（最終行を読む）→ `KeyError`
2. 足りない素材（`KeyError` のキー）。`storehouse.json` に足して直す
3. `anvil.json` の構文エラー。エラーが指す行（気づいた場所）と、本当の間違いがある行（カンマ抜け）は違う。本当の行番号を答える
4. 例外が連鎖した Traceback。最後の行ではなく根本の原因（`The above exception was the direct cause of...`）を直し、できあがった物の名前を答える
5. git のマージ衝突。`python ledger.py --setup` で衝突した状態のリポジトリができる。`git status` の案内文と衝突の印を読んで解消し、`python ledger.py` で単語を得る

- 英語のポイント：`most recent call last`、下から読む、`direct cause`、`Expecting ',' delimiter`、`Unmerged paths`、`both modified`
- Traceback の書式はバージョンで変わる（3.11以降の `^^^` など）。パスや Traceback の行番号は問いにしない

### quest-03 The Strict Server（`--help`）

1. 既定値（`(default: murmur)`）
2. サブコマンドの help にだけある option を使うと単語が出る（`oracle.py ask --help`）
3. 隠しオプション：epilog の `Environment variables:` の節にある `ORACLE_MODE=deep` を設定して実行
4. 後半：50コミットの練習用リポジトリから、`git log` の option（`--grep`、`--author`）で目的のコミットを探す。`git log -h` は短い一覧で、`--grep` や `--author` は出ない（git 2.30・2.43 で確認）。README で「`-h` は短い一覧。全部見たいときは `git log --help` か https://git-scm.com/docs/git-log」と案内する

- 英語のポイント：usage の記法（`[ ]`、`{a,b}`、`...`）、`required`、`mutually exclusive`

### quest-05 The Docs Room（公式ドキュメント）

前半は docs.python.org で調べる。後半は架空ライブラリ `starmap` のドキュメント一式（`docs/index.md` から v1・v2 の Quickstart / API Reference / FAQ）をクエストのフォルダに置き、版を取り違えると動かない仕掛けにする。

1. 整数の平方根を返す `math` の関数名（`isqrt`）
2. その関数が追加されたバージョン（項目の最後の `Added in version`）
3. `dict.get` の第2引数の名前（説明文ではなくシグネチャを読む）
4. 古い版向けに書かれた `find_star.py` を、手元の版のドキュメントで直して実行する（まず自分の版を確かめる）
5. `old.catalog` にある星 Lyra を探す。エラーメッセージと FAQ を読み、古い形式のカタログを読めるように直す

- 英語のポイント：`Added in version` / `Changed in version` / `Deprecated since`、`Raises`、`optional`
- **要確認**：外部ページなので、公開直前に文言と版を確認する

### quest-07 The Support Desk（Issue）

**3ステージ（作成済み）**：①スレッドを読み、修正が入るバージョンを答える ②スレッドの workaround（環境変数）を設定して実行する（途中に「効かない」提案が1つある）③`issues/` の5件から、open・`bug`・非 duplicate の1件を見つけ、再現手順を実行して出たコードを答える。以下は旧案。

コメント20件ほどのスレッドを Markdown で再現（`+1` や脱線を含む）。問いの例：何番の duplicate か／修正が入るバージョン／それまでの workaround（実行すると単語が出る）。後半は30件の Issue からラベルと状態で絞り込み、再現手順どおりに動かすと単語が出る。

- 英語のポイント：`repro steps`、`workaround`、`won't fix`、`closing in favor of #12`
- 実際の GitHub Issue は荒らしや変更に弱いので、ファイルで持つ

### quest-09 The Help Forum（Q&Aサイト）

**3ステージ（作成済み）**：社内 Q&A フォーラム（`forum/`）を読んで3つのスクリプトを直す。①採用された古い回答（`collections.Mapping`、3.10 で削除）ではなく、最多得票の `collections.abc` を使う ②`export.py` の `TypeError: ... is not JSON serializable` でフォーラムを検索し、duplicate で閉じられた質問から元の質問へたどって `default=str` で直す ③最多得票の `lstrip()` はコメントで間違いと指摘されている。採用された回答か Edit の `removeprefix()` を使う。罠は各ステージ1つ。以下は旧案。

回答4本（accepted だが古い、最多得票、`Edit: this no longer works` 付き、間違い）。各回答のコードを `check.py` で試すと、正しいものだけ単語が出る。後半は duplicate で閉じられた質問をたどり、元の質問の回答で解く。

- 英語のポイント：`accepted`、`Edit:`、`as of Python 3.x`、コメントでの訂正

### quest-11 The Code Notes（コードコメント）

**3ステージ（作成済み）**：古い `lunch_points.py` の docstring とコメントを読んで、3つの確認用スクリプトを直す。①Args の単位（cents）どおりに `points_for(500)` ②`deprecated` の案内どおり `weekly_bonus(5, "fri")`（罠：`TODO`・`FIXME` 付きの `bonus_v2()`）③コメントの「3」ではなくコードの `MAX_ITEMS = 5` で最大の注文。以下は旧案。

問いの例：`cast(power)` の単位（`Args:`）、`FIXME` が残る関数、`deprecated, use X instead` の代わりの関数を呼ぶと単語が出る。後半はコメントと実際のコードが食い違う（コメントが古い）場面で、コードを信じて動かす。

- 英語のポイント：`Args` / `Returns` / `Raises`、`TODO` / `FIXME` / `NOTE`、`python -m pydoc`

### quest-13 The Review Board（Pull Request）

**3ステージ（作成済み）**：Haruto の PR #57（予約注文）。①説明文の Changes にある `tests/test_preorder.py` が diff にない ②マージ後の予約の上限（`+MAX_PREORDERS = 30`。罠は変更なしの行の `MAX_ITEMS = 5`）③マージ後の main の5コミットから、上限を `MAX_PREORDERS - 1` に変えた「refactor」コミットを差分で特定（「fix」は誤字直しのおとり）。以下は旧案。

問いの例：説明文にあるのに diff に無いファイル、`Closes #N` で閉じる Issue、変更後の初期値（`-` と `+` の読み分け）。後半は複数コミットの PR から、バグを入れたコミットを説明文と diff で特定する。

- 英語のポイント：`Closes`、`BREAKING CHANGE`、`Motivation` / `Changes` / `How to test`

### quest-15 Sprint Review I（中間ボス：読み）

**3ステージ（作成済み）**：v2.0 ベータ前夜。各ステージで2ジャンルを組み合わせる。①help＋エラー（`--env beta`、JSON のカンマ抜け）②ドキュメント＋Q&A（kitchen 3.0 の `fetch_menu()` はリストを返す。採用回答は 2.x 向け）③Issue＋PR＋コメント（#63 → PR #61 の `TAX = 0.01`、コメントは 10%）。

第2〜8回のジャンルから1問ずつ、新しい題材で。

### quest-17 The Review Room（コードレビュー）

**3ステージ（作成済み）**：新人の PR #58 に付いた3人のレビュー。①`triage.txt` に仕分けを書く（承認した人、必ず直す行、返信だけの行、任意の行。どの欄が違うかは教えない）②blocking の `refund_points()` だけ直してテストを通す ③任意の nit（1 point）にも対応して `--nit` のテストを通す。以下は旧案。

問いの例：マージ前に必ず直す指摘（`nit` / `optional` / `non-blocking` との読み分け）、`Request changes` の後にすること。後半は blocking な指摘だけを当てて `test.py` を通すと単語が出る。

- 英語のポイント：`nit`、`LGTM`、`blocking`、`Could you...?`

### quest-19 The Herald（リリースノート）

**3ステージ（作成済み）**：厨房の表示ツール kitchen-display 3.0.0 と v2.1 時代の `display.json`（Northwind Lunch 本体の CHANGELOG は quest-20 で学習者が書くので、別の製品にした）。①削除された `--fullscreen` の代わりに `--mode full` で起動 ②Removed・BREAKING に合わせて設定を直す（beep → sound、font → font_size。同じ動きを保つ）③`DeprecationWarning` を MIGRATION.md で消す（refresh → refresh_ms は単位が変わるので ×1000）。3ステージとも実行して単語を得る。以下は旧案。

架空ツール `lantern-cli` の v1.0〜v2.1 の CHANGELOG と v1.2 時代の設定ファイル。問いの例：`--color` が削除された版、`--quiet` の代わり、設定を v2 用に直して実行すると単語が出る。後半は実行時の `DeprecationWarning` と移行ガイドを読み比べて直す。

- 英語のポイント：`Added` / `Changed` / `Deprecated` / `Removed` / `Fixed`、semver

### quest-21 The Postmortem Room（技術ブログ）

**3ステージ（作成済み）**：v2.0 リリース翌朝の障害。①ポストモーテムの根本原因（本番の設定が古い `pickup` のまま。罠は Timeline のデータベース）②Owner が TBD の action item（alert）③devlog「Why we keep prices in cents」の結論どおり `receipt.py` をセントの整数に直して実行（float・Decimal のままは不合格）。以下は旧案。

設計判断の devlog 1本（例：セーブデータを JSON からテキストに戻した理由）。問いの例：決め手の理由、採らなかった案、次にやること。後半はポストモーテム（timeline / root cause / action items）。第15回の発表の予習になる。答えの候補が多すぎないよう、キーワードを1つに絞って書く。

- 英語のポイント：`TL;DR`、`trade-off`、`we decided to... because...`

### quest-23 The Spec Room（仕様書）

**3ステージ（作成済み）**：Haruto の `SPEC.md`（NOX 1.0、ルール9つ）。①MUST NOT（価格を書かない）に違反した案と番号（kaito 9。Daiki の END なしは SHOULD だけ＝罠）②`sample.nox` の MUST 違反（COUNT 0 の N0107。20 は境界で OK、大文字は SHOULD、`#` はコメント）③自分で `my-orders.nox` を作り `validate.py` に通す（SHOULD は warning、MUST は ERROR）。以下は旧案。

RFC 2119 のキーワードを使った `SPEC.md` と実装 `impl_a/b/c.py`。問いの例：MUST 違反の実装、違反したルールの番号。SHOULD にしか違反していない実装は「違反ではない」という罠にする。後半は仕様を満たすファイルを作り、`validate.py` に通すと単語が出る。

- 英語のポイント：MUST / MUST NOT / SHOULD / MAY の強さの違い

## 書くクエスト

2026-11-12 から、ステージは1・2 の2つ（quest-14・18 だけステージ3があり、現場に本物の PR とレビューを出す）。自分のゲームと同僚からの依頼（`inbox/`）はなくした。

- **環境**：GitHub Codespaces を前提にする。codespace はクエストの fork の1つだけを使う。README に Windows・macOS 向けの説明は書かない

| Quest | 書くもの | チェッカーが見ること |
|---|---|---|
| 02 The Kind Error | ランチ端末の3つのエラーに出すメッセージ | 入力された値を含む、次にすること（Try / Use / Run …）を書いている、長さの上限、全部大文字や責める言い方がない |
| 04 The Clear Help | CLI の description と各 option の help | すべての option に help がある、argparse の慣習（小文字で始め、末尾にピリオドを付けない）、既定値は `%(default)s` で示す |
| 06 The Docs Writer | 関数1つの説明ページ | Parameters / Returns / Example の見出し、Example のコードが doctest で通る |
| 08 The Bug Report | 壊れたスクリプトのバグ報告 `issue.md` | Steps to reproduce / Expected / Actual / Environment の見出し、番号付きの手順、Actual に実際のエラー行がそのまま入っている |
| 10 The Good Question | 質問の投稿 `question.md` | タイトルが具体的な疑問文（"help" や "urgent" だけではない）、コードブロックを実行すると問題が再現する、What I tried がある |
| 12 The Docstring Desk | 3つの関数の docstring | 1行目が命令形の要約、Args が実際の引数と一致する、Returns がある |
| 14 The Proposal | diff に付ける PR のタイトルと説明 | `type: subject` の形式（`check_pr.py` のルールを流用）、Summary / Changes / How to test、正しい `Closes #N`、変更したファイルをすべて挙げている |
| 16 Sprint Review II | コミットメッセージ、エラーメッセージ、help の混合 | 02〜14 のルールの組み合わせ |
| 18 The Reviewer | PR へのレビューコメント `review.md` | 行番号を指している、`blocking:` / `nit:` / `question:` のラベル、本当のバグがある行を blocking にしている |
| 20 The Release Notes | コミット一覧から v1.3.0 の CHANGELOG | Keep a Changelog の見出し、各コミットの分類、`## [1.3.0] - YYYY-MM-DD`、破壊的変更を明記 |
| 22 The Devlog | 短い devlog `devlog.md` | 冒頭の TL;DR、100〜300語、because を使った判断理由の文、PR へのリンク |
| 24 The Spec Writer | セーブファイル形式の仕様 `SPEC.md` | 各ルールに RFC 2119 のキーワード（大文字）が1つずつ、ルールに番号がある、例に出てくる項目をすべて規定している |

### quest-10 The Good Question（質問を書く）

**2パート（作成済み。2026-11-12 に Part 3 を削除）**：`points.py` で 3ドルと5ドルの昼食が同じ2ポイントになる（`round(2.5)` が 2 になる、banker's rounding）。その疑問を `question.md` に書く。①題と4つの見出し（What I want to do / Code / What happened / What I tried）を埋める ②題は `?` で終わる5〜20語の疑問文、Code は10行以内の `python` コードブロックで、チェッカーが空のフォルダで単独実行する（`points.py` を import すると不合格）。What happened に実際の出力を1行そのまま写す。What I tried は箇条書き

### quest-14 The Proposal（PR を書く）

**3パート（作成済み）**：第6回の「ポイントの謎」を直す新人の初めての PR。①`pr.md` のタイトル（`type: subject`、バグ修正なので `fix`）②説明文（Summary・Changes・How to test、`Closes #52`、Changes は `change.diff` の3ファイルと過不足なく一致）③現場に `team/YOUR-ID.md` を足す PR（2026-11-12 から。チェッカーは GitHub API で fork 元と本人の最新の PR を読む。**api.github.com の読み取りは未確認**。通しリハーサルで確かめる）。

### quest-16 Sprint Review II（中間ボス：書き）

**2パート（作成済み。2026-11-12 に Part 3 を削除）**：①`server.py` の ERRORS と help（Quest 2・4 のルール）②`night.py late.json` のバグ報告と、修正のコミットメッセージ（`fix:`）

### quest-18 The Reviewer（レビューを書く）

**3パート（作成済み）**：Daiki の PR #66（在庫）をレビューする `review.md`。①`Decision:` と `- line N: label: ...` を3つ以上、ていねいに、`question:` を1つ ②本当のバグ（8行目 `>` → `>=`）だけを blocking にし、結論は Request changes ③班の人のチームのページの PR に GitHub で本物のレビュー（API で reviews と comments を読む。**api.github.com の読み取りは未確認**）。

### quest-20 The Release Notes（CHANGELOG を書く）

**2パート（作成済み。2026-11-12 に Part 3 を削除）**：物語の山場。`commits.txt`（10コミット）から v2.0.0 の CHANGELOG。①Added・Fixed に分け、docs・refactor・test は書かない ②BREAKING（Changed・Removed）、Deprecated、`## Contributors`（コミットした全員と自分の ID。`--stage 2 YOUR-ID`）

### quest-22 The Devlog（devlog を書く）

**2パート（作成済み。2026-11-12 に Part 3 を削除）**：`notes.md`（ポイントの謎の修正）から devlog。①タイトル・TL;DR（40語以内）・見出し2つ以上・100〜300語 ②because、but/however/trade-off、`#58`、1文の平均20語以内、英語のみ。模範例は `hints/clear/quest-22.md`。

### quest-24 The Spec Writer（仕様を書く）

**2パート（作成済み。2026-11-12 に Part 3 を削除）**：`notes.md`（ポイントカードのファイルの決めごと）から `SPEC.md`。①RFC 2119 への言及、番号付きルール5つ以上、1ルールに大文字のキーワード1つ ②全項目にルール、名前は MUST NOT、note は MAY、最後の100件は SHOULD、正しい JSON の例

### quest-12 The Docstring Desk（docstring を書く）

**2パート（作成済み。2026-11-12 に Part 3 を削除）**：`menu.py` の3関数（`total_price`・`find_item`・`print_menu`）に docstring を書く。①1行目（動詞の原形、`.` で終わる、72字以内、2行目は空行）②Args・Returns・Raises をコードに合わせる（引数・return・raise を ast で調べる。不要な節も指摘する）

### quest-08 The Bug Report（バグ報告を書く）

**2パート（作成済み。2026-11-12 に Part 3 を削除）**：壊れた `tip.py`（人数0で ZeroDivisionError）のバグ報告を `issue.md` に書く。①題と4つの見出しを埋める ②チェッカーが書かれたコマンドを実行して本当に失敗するか確かめ、Actual に実際のエラー最終行が入っているか、Environment に Python 版と OS があるかを見る。エラー文は Python の版で変わる（`float division by zero` など）ので、チェッカーは実行結果と照合する。

### quest-02 The Kind Error（エラーメッセージを書く）

練習の題材は架空のお店 `shop.py` と、そのメッセージを集めた `messages.json`。

1. 乱暴な3つのメッセージを、落ち着いた丁寧な文に書き直す
2. 同じ3つを役に立つ文にする。「何が起きたか」と「次に何をするか」の短い2文にし、プレースホルダーで情報を見せる
3. 空の3つ（`empty_command`、`already_have`、`bag_full`）を一から書く。お店を動かして、いつ出るかを確かめる
4. ゲームの `main.py` に `ERRORS = {...}` 辞書を作り、3つ以上のメッセージを書く（1つ以上にプレースホルダー）。ゲームの中で実際に使う

### quest-04 The Clear Help（help テキストを書く）

練習の題材は argparse を使った `telescope.py`。

1. 空の `help=""` をすべて書く（各 option を実行して何をするか確かめる）
2. 既定値のある option に `%(default)s` を書く。チェッカーは `--help` が動くことも確かめる
3. `description`（1文）と、例を1つ以上含む `epilog` を書く。チェッカーは例を実際に実行する
4. ゲームの `main.py` に `COMMANDS = {...}` 辞書を作る（3つ以上、`help` と `quit` を含む、Part 1 と同じ書き方）。`help` と打ったときに表示する

### quest-06 The Docs Writer（関数の説明ページを書く）

練習の題材は `journey.py` の `travel_time()`。README に見本のページ（`add_gold()`）を載せる。

1. `travel_time.md` の骨組み：タイトルの下に1文、`## Parameters` / `## Returns` / `## Example` の見出しをこの順で
2. すべての引数を1項目ずつ書き、既定値があれば `Default: ...` を書く。Returns に戻り値を書く
3. Example に動く例を2つ以上書く。doctest で実行して確かめる
4. ゲームの関数を1つ選び、`docs/function.md` にページを書く。例はゲームの関数で実行するので、`main.py` を読み込んだだけでゲームが始まらないよう `if __name__ == "__main__":` で始める
