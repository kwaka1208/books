# 「2048」ゲーム開発ではじめる React.js + TypeScript

人気パズルゲーム「2048」の開発を通じて、React.jsとTypeScriptの基本を学ぶ初心者向けチュートリアルです。
[Astro](https://astro.build/) + [Starlight](https://starlight.astro.build/) で作っています。

## 開発

```bash
npm install
npm run dev      # http://localhost:4321
npm run build    # dist/ に静的サイトを出力
npm run preview  # ビルド結果を確認
```

## 構成

```
src/
├── assets/cover.png           # トップページの画像
├── content/docs/index.mdx     # トップページ
└── content/docs/chapters/     # 各章（sidebar.order で並び順を指定）
scripts/convert-from-zenn.mjs  # Zennの本から章を変換するスクリプト
```

## Zennの原稿から取り込み直す

元原稿は Zenn の `books/react-2048-tutorial` です。

```bash
node scripts/convert-from-zenn.mjs <zennリポジトリ>/books/react-2048-tutorial
```

変換内容:

- `:::message` → `:::note`、`:::message alert` → `:::caution`
- URLだけの行（Zennのリンクカード）→ 通常のリンク
- ファイル名の番号（`01_` など）を外してスラッグにし、番号は `sidebar.order` に移す

## 公開

`main` に push すると GitHub Actions（`.github/workflows/deploy.yml`）でビルドされ、GitHub Pages に公開されます。

https://kwaka1208.github.io/react-2048-tutorial/

サイト内リンクを手で書くときは `/react-2048-tutorial/` から始めてください（`astro.config.mjs` の `base`）。
