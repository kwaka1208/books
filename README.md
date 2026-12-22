# crossroads books

プログラミング・ITの入門書を [Astro](https://astro.build/) + [Starlight](https://starlight.astro.build/) でまとめたサイトです。
本ごとに独立したサイドバーを持ち、それぞれ個別の URL でリンクできます。

https://books.crssrds.jp/

| 本 | URL |
|---|---|
| 「2048」ゲーム開発ではじめる React.js + TypeScript | `/react-2048-tutorial/` |
| プロフィールサイト制作ではじめる Astro + GitHub Pages | `/astro-website-tutorial/` |
| はじめてのGitとGitHub | `/git-github-tutorial/` |
| ゼロから始めるNode.js入門 | `/nodejs-intro/` |
| 開発環境構築ガイド | `/dev-env-setup/` |
| じゃんけんで学ぶプログラミング | `/janken-algorithm/` |
| pygameでゲームを作ろう | `/pygame-programming/` |
| PythonでWebAPIを使ってみよう | `/python-with-webapi/` |
| 子どものためのデジタル安全設定 | `/parental-control/` |

各章は `/<本>/<章>/` です（`src/content/docs/<本>/<章>.md` のファイル名。例: `/react-2048-tutorial/setup/`）。

## 開発

```bash
npm install
npm run dev      # http://localhost:4321/
npm run build    # dist/ に静的サイトを出力
npm run preview  # ビルド結果を確認
```

## 構成

```
src/content/docs/index.mdx     # トップページ（本の一覧）
src/content/docs/<本>/         # 各本（index.mdx が表紙ページ、*.md が各章）
src/data/site.json             # サイト名・URL・説明文・運営者（astro.config.mjs と SEO の設定が参照）
src/data/books.json            # 本の一覧と並び順（サイドバーとトップページが参照）
src/data/covers.ts             # 表紙の文言と色（手で編集する。OGP画像も参照する）
scripts/build-og.mjs           # OGP画像を作るスクリプト（design/og/ に SVG、public/og/ に PNG）
src/routeData.ts               # ページごとの <title>・説明文・OGP 画像・構造化データの設定
src/utils/seo.ts               # 説明文の自動生成・構造化データ（JSON-LD）・章の一覧
src/pages/llms.txt.ts          # AI 向けの目次 /llms.txt と、本文をまとめた /llms-full.txt
public/robots.txt              # クローラー向けの設定（サイトマップの場所）
src/data/preview.ts            # 下書きも含めた一覧ページ（自分の確認用）の URL を決める定数
src/pages/[preview].astro      # 下書きも含めた一覧ページ
src/data/categories.ts         # トップページのカテゴリー（手で編集する）
src/styles/custom.css          # 文字サイズの段階など、サイト全体のスタイル
src/assets/images/             # 本文の画像（章から相対パスで参照する）
src/components/                # 表紙（CoverArt）・表紙ページ・本の一覧・左メニュー（章ごとに開け閉め）の部品
src/utils/chapters.ts          # 章見出しのページで、節を章ごとにまとめる（「章と節に分ける」を参照）
src/plugins/external-links.mjs # 本文の外部リンクを新しいタブで開く（astro.config.mjs の markdown で使う）
src/data/northwind.ts          # Northwind Developers と Rookie Quest の教員用ガイドの場所（「Northwind Developers」を参照）
src/pages/northwind-developers/ # Northwind Developers のページ（src/northwind/ が外枠と部品、public/northwind-developers/ が見た目と検索）
```

原稿はこのリポジトリの `src/content/docs/<本>/` を直接編集します。

## 本を追加する

1. `src/content/docs/<本>/` を作り、表紙ページ `index.mdx` と各章の `.md` を置く（既存の本を参考に）
   - 章の並び順はフロントマターの `sidebar.order` で決まる（表紙ページは `0`）
   - 表紙ページの `<BookCover slug="<本>" start="<最初の章>" />` で、表紙と「読みはじめる」ボタンを表示する
2. `src/data/books.json` に本の情報（`slug` `title` `summary` `topics` `chapters`＝章の数）を追加する（`summary` は検索結果に出る説明文にもなる）
   - `published` を `false` にすると、トップページの一覧・`/llms.txt`・サイトマップ・サイト内検索に載らず、各ページに `noindex` が付く（URL を知っていれば読める）。書き上がったら `true` にする
3. `src/data/covers.ts` に表紙の文言と色を追加する
4. `src/data/categories.ts` のどれかのカテゴリーにスラッグを追加する
5. `node scripts/build-og.mjs` で OGP 画像を作る

## 下書きも含めた一覧ページ（確認用）

公開前の本も含めて、すべての本を並べたページがあります。下書きの本には「下書き」の印が付きます。

- URL は `https://books.crssrds.jp/<PREVIEW_PATH>/`。`PREVIEW_PATH` は `src/data/preview.ts` の定数で、変えて公開し直すと URL が変わる（前の URL は見られなくなる）
- ページには `noindex, nofollow` を付け、どこからもリンクせず、サイトマップ・サイト内検索・`/llms.txt` にも載せない
- パスワードで守っているわけではないので、URL を知っている人は誰でも見られる。このリポジトリは公開しているため、定数の値も GitHub で見られる

## 章と節に分ける

ページ数の多い本は、1ファイルを1節とし、いくつかの節をまとめて1章にできます。
章の始まりに「章見出しのページ」を置き、フロントマターに `chapterHeading: true` を書きます。

```yaml
---
title: "第1章 まず公開する"
chapterHeading: true
sidebar:
  order: 100
---

この章では、作ったアプリをインターネットに公開します。
```

- `sidebar.order` の順に並べたとき、章見出しのページのあとに並ぶページが、次の章見出しの手前までその章の節になる
  - 章ごとに order の桁を分けておくと、あとから節を足しやすい（例: 第1章の見出し `100`、節 `101` `102`…、第2章の見出し `200`…）
  - 付録など、最後の章に入れたくないページがあるときは、「付録」の章見出しのページを置く
- 最初の章見出しより前のページ（表紙ページ・はじめに など）は、どの章にも入らない
- 左メニューでは、章の名前を押すと章見出しのページへ移り、横の ▶ で節を開け閉めできる。開いているページの章は、いつも開いた状態で表示する
- 章見出しのページには、本文の下にその章の節の一覧（タイトルと説明文）が自動で入る。本文には章の概要だけを書けばよい
- 章見出しのページがない本は、これまでどおり、すべてのページを1列に並べる

しくみは `src/utils/chapters.ts`（章のまとめ方）、`src/components/ChapterSidebarList.astro`（左メニュー）、`src/components/MarkdownContent.astro`（節の一覧）にあります。

## Northwind Developers と Rookie Quest の教員用ガイド

本「Rookie Quest」（`/rookie-quest/`）のクエストに出てくる架空の会社のサイト Northwind Developers を、`/northwind-developers/` に置いています（2026-12-22 に `kwaka1208.github.io/northwind-developers/` から移しました）。

| 場所 | 中身 |
|---|---|
| `/northwind-developers/answers/` | Northwind Answers（Q&A フォーラム） |
| `/northwind-developers/docs/` | ライブラリ（`phonebook`・`kitchen`）のドキュメント |
| `/northwind-developers/staff-k7q2/` | Rookie Quest の教員用ガイド（台本・ヒント・攻略記録・解説など。答えが書かれている） |

- Northwind Developers は本物の開発者向けサイトに似せるため、Starlight を使わず、独自の見た目にしています（`src/pages/northwind-developers/`・`src/northwind/`・`public/northwind-developers/`）
- 教員用ガイドは Starlight のページです。左メニューは `astro.config.mjs` の `rookie-quest-staff` で作ります
- 中身（`src/content/northwind/` と `src/content/docs/northwind-developers/staff-k7q2/`）は、Rookie Quest のリポジトリ（非公開）で `make site` を実行して書き出します。**このリポジトリでは直接編集しません**（書き出すたびに入れ替わります）
- どちらもサイトマップに載せず、`noindex` を付けています。教員用ガイドは `nofollow` も付け、サイト内検索と `/llms.txt` にも載せません。どこからもリンクしません（`src/data/northwind.ts`・`src/routeData.ts`）
- 教員用ガイドは公開リポジトリに置いているので、場所を知っていれば誰でも読めます。答えを見られることは許容しています

## SEO・AI 向けの設定

検索エンジンと AI（ChatGPT・Claude・Perplexity などの検索や回答）に内容が正しく伝わるよう、次の設定をしています。設定は `src/routeData.ts` と `src/utils/seo.ts` にまとめています。

| 項目 | 内容 |
|---|---|
| `<title>` | トップはサイト名、表紙は「本のタイトル \| crossroads books」、章は「章のタイトル \| 本のタイトル \| crossroads books」 |
| 説明文（meta description） | トップは `site.json` の `description`、表紙は `books.json` の `summary`、章はフロントマターの `description` |
| 構造化データ（JSON-LD） | 運営者（Organization）・代表者（Person）・サイト（WebSite）・本（Book と章の一覧）・章（Article）・パンくずリスト。会社と代表者は crssrds.jp と同じ `@id`（`https://crssrds.jp/#organization`・`#founder`）で指し、名前・ロゴ・`sameAs` は `site.json` の `publisher` に crssrds.jp と同じものを書く |
| サイトマップ | Starlight が `/sitemap-index.xml` を自動で作る |
| `robots.txt` | すべてのクローラーに公開し、サイトマップの場所を伝える。`Content-Signal: search=yes, ai-input=yes, ai-train=yes`（[Content Signals](https://contentsignals.org/)）で、検索・AI による参照・AI の学習のいずれにも使ってよいことを明記する |
| `/llms.txt` | AI 向けの目次。本と章のタイトル・URL・説明文を並べる |
| `/llms-full.txt` | すべての本の本文を Markdown のまま 1 つにまとめたもの |

章の説明文は、フロントマターに `description` がなければ本文の最初の段落から自動で作ります（120字まで）。
最初の段落が「次のコマンドを入力してください」のような手順だけの章は、説明文として読めるものを `description` に書いてください。

```yaml
---
title: "画面に四角を描いてみよう"
description: "pygameで最初のプログラムを書き、ウィンドウを開いて画面に四角形を描きます。"
---
```

本の表紙ページ（`index.mdx`）には `description` を書きません。`books.json` の `summary` が使われます。

## 表紙

表紙は画像ではなく CSS で描いています（`src/components/CoverArt.astro`）。
文言と色は `src/data/covers.ts` で本ごとに設定します。タイトルの `{ }` で囲んだ部分がアクセントカラーになります。
色は `sky` `lavender` `peach` `mint` `sand` `lemon` `lime` `aqua` `rose` から選びます（パステルの背景・円・アクセントの組み合わせも `covers.ts` の `PALETTES` で定義）。
本を追加したときは、ここにも表紙の文言を追加してください（ないとビルドエラーになります）。

## OGP画像

SNS でシェアされたときの画像（1200×630）も、表紙と同じデザインで作っています。

- 本の表紙・各章のページ: `public/og/<本>.png`（その本の表紙の文言と色）
- トップページなど: `public/og/site.png`

`covers.ts` の文言や色を変えたとき、本を追加したときは、次のコマンドで作り直してください。

```bash
node scripts/build-og.mjs
```

元データの SVG を `design/og/` に書き出し、そこから PNG を `public/og/` に書き出します（PNG は直接編集しません）。
書体は Hiragino Sans（macOS）または Noto Sans CJK JP を使うので、どちらかが入った環境で実行してください。
ページへの設定（`og:image` など）は `src/routeData.ts` で行っています。
SNS は画像をキャッシュするため、差し替えてもしばらく古い画像が表示されることがあります。

ファビコン（`public/favicon.svg`）も表紙に合わせたパステル調（`sky` の色）です。

## カテゴリー

トップページは `src/data/categories.ts` のカテゴリーごとにセクションを分けて表示します。
本を追加したら、どれかのカテゴリーの `books` にスラッグを追加してください（入れ忘れた本は最後の「その他」に表示されます）。

## 文字サイズ

本文 16px を基準に、ページタイトル 28px、h2 22px、h3 18px、h4 以下 16px としています（スマホではタイトル 24px、h2 20px）。
値は `src/styles/custom.css` にまとめています。

## 公開

`main` に push すると GitHub Actions（`.github/workflows/deploy.yml`）でビルドされ、GitHub Pages に公開されます。
独自ドメイン `books.crssrds.jp` はリポジトリの Settings → Pages の Custom domain で設定しています。
GitHub Actions で公開しているため、`CNAME` ファイルは使いません（置いても無視されます）。
ドメインを変えるときは、Settings の Custom domain と `src/data/site.json` の `url`、`public/robots.txt` の `Sitemap` を合わせて変更してください。
DNS では `books.crssrds.jp` を `kwaka1208.github.io` への CNAME レコードにしています。
