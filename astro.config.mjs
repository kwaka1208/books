// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import starlight from '@astrojs/starlight';
import mermaid from 'astro-mermaid';
import starlightSidebarTopics from 'starlight-sidebar-topics';
import books from './src/data/books.json' with { type: 'json' };
import { NORTHWIND_PATH, STAFF_PATH } from './src/data/northwind.ts';
import { PREVIEW_PATH } from './src/data/preview.ts';
import site from './src/data/site.json' with { type: 'json' };
import { satteri } from '@astrojs/markdown-satteri';
import externalLinks from './src/plugins/external-links.mjs';

// GitHub Pages に独自ドメインで公開する（ドメインは Settings → Pages の Custom domain で設定）
// 公開前の本（books.json の published が false）のページと、確認用の一覧ページは、サイトマップに載せない
// Northwind Developers（Rookie Quest に出てくるサイト）と教員用ガイドも載せない（src/data/northwind.ts）
const hidden = [...books.filter((book) => !book.published).map((book) => book.slug), PREVIEW_PATH, NORTHWIND_PATH].map(
  (path) => `/${path}/`,
);

// Rookie Quest の教員用ガイドの左メニュー（フォルダごとに開け閉めする）
const staffSection = (label, dir) => ({
  label,
  collapsed: true,
  items: [{ autogenerate: { directory: `${STAFF_PATH}/${dir}` } }],
});

export default defineConfig({
  site: site.url,
  markdown: {
    // 本文の外部リンクは新しいタブで開く（Astro 7 の Markdown 処理 Sätteri の hast プラグイン）
    processor: satteri({ hastPlugins: [externalLinks({ site: site.url })] }),
  },
  integrations: [
    // 本文の ```mermaid のコードブロックを図として表示する（Starlight より前に置く）
    // ライト・ダークの切り替えに合わせて、図の配色も切り替える
    mermaid({ theme: 'neutral', autoTheme: true, enableLog: false }),
    // Starlight も既定でサイトマップを作るが、ここで追加すると Starlight は自分の分を作らない
    sitemap({
      filter: (page) => !hidden.some((path) => new URL(page).pathname.startsWith(path)),
    }),
    starlight({
      title: site.title,
      description: site.description,
      defaultLocale: 'root',
      locales: { root: { label: '日本語', lang: 'ja' } },
      customCss: ['./src/styles/custom.css'],
      // ページごとに OGP 画像を設定する
      routeMiddleware: './src/routeData.ts',
      components: {
        // 左メニューは読んでいる本の目次だけにし、章ごとに節を開け閉めできるようにする
        Sidebar: './src/components/Sidebar.astro',
        // 章見出しのページの本文の下に、その章の節の一覧を入れる
        MarkdownContent: './src/components/MarkdownContent.astro',
        // ページ送りのボタンは「前へ」「次へ」の文字を外し、矢印と章タイトルだけにする
        Pagination: './src/components/Pagination.astro',
      },
      plugins: [
        // 本ごとにサイドバーを切り替える
        starlightSidebarTopics(
          books.map((book) => ({
            id: book.slug,
            label: book.title,
            link: `/${book.slug}/`,
            items: [{ autogenerate: { directory: book.slug } }],
          })).concat({
            id: 'rookie-quest-staff',
            label: 'Rookie Quest 教員用ガイド',
            link: `/${STAFF_PATH}/`,
            items: [
              { label: 'はじめに', link: `/${STAFF_PATH}/` },
              { ...staffSection('クエストの概要', 'quests'), collapsed: false },
              staffSection('進行台本', 'scripts'),
              staffSection('ヒントカード', 'hints'),
              staffSection('攻略記録', 'clear'),
              staffSection('解説', 'explanations'),
              { label: 'ルーブリック', link: `/${STAFF_PATH}/rubric/` },
              { label: 'クエスト計画', link: `/${STAFF_PATH}/plan/` },
              { label: '物語と世界観', link: `/${STAFF_PATH}/story/` },
            ],
          }),
          { exclude: ['/', '/index', `/${PREVIEW_PATH}`] },
        ),
      ],
    }),
  ],
});
