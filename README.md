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
src/data/books.json            # 本の一覧と並び順（サイドバーとトップページが参照）
src/data/covers.ts             # 表紙の文言と色（手で編集する。OGP画像も参照する）
scripts/build-og.mjs           # OGP画像を作るスクリプト（design/og/ に SVG、public/og/ に PNG）
src/routeData.ts               # ページごとの OGP 画像の設定
src/data/categories.ts         # トップページのカテゴリー（手で編集する）
src/styles/custom.css          # 文字サイズの段階など、サイト全体のスタイル
src/assets/images/             # 本文の画像（章から相対パスで参照する）
src/components/                # 表紙（CoverArt）・表紙ページ・本の一覧の部品
```

原稿はこのリポジトリの `src/content/docs/<本>/` を直接編集します。

## 本を追加する

1. `src/content/docs/<本>/` を作り、表紙ページ `index.mdx` と各章の `.md` を置く（既存の本を参考に）
   - 章の並び順はフロントマターの `sidebar.order` で決まる（表紙ページは `0`）
   - 表紙ページの `<BookCover slug="<本>" start="<最初の章>" />` で、表紙と「読みはじめる」ボタンを表示する
2. `src/data/books.json` に本の情報（`slug` `title` `summary` `topics` `chapters`＝章の数）を追加する
3. `src/data/covers.ts` に表紙の文言と色を追加する
4. `src/data/categories.ts` のどれかのカテゴリーにスラッグを追加する
5. `node scripts/build-og.mjs` で OGP 画像を作る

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
ドメインを変えるときは、Settings の Custom domain と `astro.config.mjs` の `site` を合わせて変更してください。
DNS では `books.crssrds.jp` を `kwaka1208.github.io` への CNAME レコードにしています。
