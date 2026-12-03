# crossroads books

Zenn で公開している本を [Astro](https://astro.build/) + [Starlight](https://starlight.astro.build/) でまとめたサイトです。
本ごとに独立したサイドバーを持ち、それぞれ個別の URL でリンクできます。

https://kwaka1208.github.io/books/

| 本 | URL |
|---|---|
| 「2048」ゲーム開発ではじめる React.js + TypeScript | `/books/react-2048-tutorial/` |
| プロフィールサイト制作ではじめる Astro + GitHub Pages | `/books/astro-website-tutorial/` |
| はじめてのGitとGitHub | `/books/git-github-tutorial/` |
| ゼロから始めるNode.js入門 | `/books/nodejs-intro/` |
| 開発環境構築ガイド | `/books/dev-env-setup/` |
| じゃんけんで学ぶプログラミング | `/books/janken-algorithm/` |
| pygameでゲームを作ろう | `/books/pygame-programming/` |
| PythonでWebAPIを使ってみよう | `/books/python-with-webapi/` |
| 子どものためのデジタル安全設定 | `/books/parental-control/` |

各章は `/books/<本>/<章>/` です（Zenn の章名から先頭の番号を外したもの。例: `/books/react-2048-tutorial/setup/`）。

## 開発

```bash
npm install
npm run dev      # http://localhost:4321/books/
npm run build    # dist/ に静的サイトを出力
npm run preview  # ビルド結果を確認
```

## 構成

```
scripts/books.json             # 取り込む本と並び順（ここを編集して本を追加・削除）
scripts/convert-from-zenn.mjs  # Zenn の原稿から変換するスクリプト
src/content/docs/index.mdx     # トップページ（本の一覧）
src/content/docs/<本>/         # 各本（index.mdx が表紙ページ、*.md が各章）
src/data/books.json            # 本の一覧（変換スクリプトが生成。サイドバーとトップページが参照）
src/assets/covers/             # 表紙画像（変換スクリプトがコピー）
src/assets/images/             # 本文の画像（変換スクリプトがコピー）
src/components/                # 表紙ページ・本の一覧の部品
```

`src/content/docs/<本>/`、`src/data/books.json`、`src/assets/` は変換スクリプトの出力です。原稿の修正は Zenn 側で行い、変換し直してください。

## Zenn の原稿から取り込み直す

```bash
node scripts/convert-from-zenn.mjs <zennリポジトリのパス>
```

変換内容:

- `:::message` → `:::note`、`:::message alert` → `:::caution`
- `:::details タイトル` → `<details>`
- コードブロックのファイル名（` ```js:astro.config.mjs `）→ ` ```js title="astro.config.mjs" `
- `/images/...` の画像 → `src/assets/images/` にコピーして相対パスで参照（`=300x` の幅指定も反映）
- URL だけの行（Zenn のリンクカード）→ 通常のリンク
- 取り込んだ本への Zenn の URL → サイト内のリンク
- 章のファイル名から先頭の番号（`01_` など）を外して URL にし、並び順はフロントマターに移す
- 表紙ページの「前へ」と最終章の「次へ」は出さない（別の本につながらないように）

## 公開

`main` に push すると GitHub Actions（`.github/workflows/deploy.yml`）でビルドされ、GitHub Pages に公開されます。
リポジトリ名を変えた場合は、`astro.config.mjs` の `base` と `scripts/convert-from-zenn.mjs` の `BASE` を合わせてください。
