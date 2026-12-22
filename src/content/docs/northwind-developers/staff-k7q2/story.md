---
title: "物語と世界観"
pagefind: false
---

クエストの舞台、登場人物、15回を通した物語の流れをまとめる。

## 舞台

- **Northwind**（ノースウィンド）：社員5人ほどの小さなソフトウェア会社。社員食堂向けの注文アプリ「Northwind Lunch」、メモのツール「Notes」などを作っている
- 学習者（`you`）は、今日入社した新入社員。名前も所属も出てこない
- 先輩エンジニアの **Misaki** が、各部署を案内してくれる。すべてのクエストの「Maintainers」は Misaki
- 新入社員は、現場で毎日使われる英語の文書（README、エラーメッセージ、Issue、PR など）を読み、書きながら、会社の仕事を覚えていく
- 書く仕事も、すべて会社の本物の仕事。練習用の作品は作らない（2026-11-12 に「自分のゲーム」をやめた。物語の外の宿題になり、山場が下がるため）
- 現場は、Northwind のリポジトリでもある。新入社員はそこに本物の PR を出す：第8回にチームのページ（`team/`）、第14回に新人のためのクエスト（`welcome/`）
- 同期の新入社員3〜4人が「班」になる。班の仲間は、互いの PR をレビューし、互いが作ったクエストを解いて Issue を送り合う

## 登場人物

| 名前 | 役 | 出る場面 |
| --- | --- | --- |
| Misaki | 先輩エンジニア。案内役 | すべてのクエスト |
| Haruto | リーダー（CTO） | ビルド、リリース、仕様 |
| Yui | カスタマーサポート | Issue、Q&A |
| Daiki | 運用（ops） | コマンド、デプロイ |
| Kaito | QA（テスト担当） | バグ報告、レビュー |
| Haruka | ドキュメントとデザイン | ドキュメント、リリースノート |
| Tomoki | お客さん | Issue の投稿者 |

Issue や PR では、`@yui-dev`、`@daiki-ops` のように、名前と短い印を組み合わせた GitHub ID で登場する。

## 物語の流れ

### 第1〜6回：仕事を覚える

入社初日から、社内のいろいろな場所を回って、現場の英語に慣れていく。

| 回 | クエスト | 場面 |
| --- | --- | --- |
| 1 | 00 The First Day | 入社初日。受付で README を読み、社内 Wi-Fi の合言葉を探す |
| 2 | 01 The Broken Build / 02 The Kind Error | ビルドが止まった朝。Haruto に頼まれてエラーを読む。昼はランチの注文端末のメッセージを優しくする |
| 3 | 03 The Strict Server / 04 The Clear Help | 運用ツールの help を読む。レポートツールの help を書く |
| 4 | 05 The Docs Room / 06 The Docs Writer | 社内の電話帳ライブラリのドキュメントを読む。配達時間の関数のページを書く |
| 5 | 07 The Support Desk / 08 The Bug Report | サポート窓口の Issue を読む。割り勘ツールのバグ報告を書く |
| 6 | 09 The Help Forum / 10 The Good Question | Yui に社内 Q&A フォーラム（Northwind Answers）を教わる。Kaito が見つけた「ポイントの謎」を質問にする |

### 第7〜13回：Northwind Lunch v2.0 のリリース

チームは Northwind Lunch v2.0 のリリースに向かう。新入社員は、教わる側から、自分で決める側へ変わっていく。

| 回 | クエスト | 場面 |
| --- | --- | --- |
| 7 | 11 The Code Notes / 12 The Docstring Desk | **始まり**。Haruto が「来月、Northwind Lunch v2.0 を出す」と宣言する。新入社員は古いポイント計算のコードの担当になり、コメント（`TODO`・`FIXME`・`deprecated`、コードと食い違う古いコメント）を読む。直す関数に docstring を書く |
| 8 | 13 The Review Board / 14 The Proposal | **初めての貢献**。Haruto の「予約注文」機能の PR を読み、説明文と diff から、バグを入れたコミットを探す。新入社員は初めての PR を出し、第6回の「ポイントの謎」（`round(2.5)` が 2 になる）を直す。それから、現場のチームのページに自分のページを足す PR を本当に出す（マージは第10回のレビューのあと） |
| 9 | 15 Sprint Review I / 16 Sprint Review II | **危機**。v2.0 ベータ版の前夜、いろいろなものが一度に壊れる。これまで読んだもの・書いたものを総動員して、時間内に立て直す |
| 10 | 17 The Review Room / 18 The Reviewer | **磨き上げ**。Misaki が新入社員の PR にレビューを付ける。`blocking`・`nit`・`question` を読み分け、直すべきものだけ直す。次は立場が逆になり、新入社員が Daiki の PR をレビューする。最後に、班の人のチームのページの PR に本物のレビューを付ける |
| 11 | 19 The Release Desk / 20 The Release Notes | **山場：v2.0 リリースの日**。v2.0 に必要な厨房の表示ツール（kitchen-display 3.0）が動かない。CHANGELOG と `DeprecationWarning` を読み、古い起動方法と設定を新しい版に合わせる。新入社員は v2.0.0 の CHANGELOG を書き、貢献者の欄に初めて自分の GitHub ID を載せる |
| 12 | 21 The Postmortem Room / 22 The Devlog | **その後**。リリースの翌朝に小さな障害が起きる。Daiki のポストモーテム（timeline・root cause・action items）と Haruto の設計判断の記事を読む。新入社員は v2.0 で自分がしたことを devlog に書く |
| 13 | 23 The Spec Room / 24 The Spec Writer | **次へ**。次の版（v3）の仕様を決める。`SPEC.md` の MUST・SHOULD を読み、仕様に違反している実装案を見つける。新入社員は仕様を書く側に回る |

### 第14・15回：今度は案内する番

第13回の終わりに Misaki が言う。「来月、新しい人が入ってくる。今度はあなたが案内する番だよ」

第14回、新入社員は来月の新人のために、小さなクエストを英語の README で作る（現場の `welcome/YOUR-ID/`）。初日の自分が README を読んで Wi-Fi の合言葉を探したように、新人が README だけで答えにたどり着けるようにする。班の人のクエストを README だけで解き、迷ったところを Issue で送る。

第15回、自分のクエストに届いた Issue に答えて直す PR を出し、15回でできるようになったことを発表する。読む側から、書く側、案内する側へ。

### 回をつなぐ糸：ポイント計算

物語は、ランチのポイント計算でつながっている。

第6回に Kaito が見つけた謎を質問にする → 第7回にそのコードの担当になる → 第8回に自分の PR で直す → 第10回にレビューを受ける → 第11回の CHANGELOG に載る
