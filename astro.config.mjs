// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import starlightSidebarTopics from 'starlight-sidebar-topics';
import books from './src/data/books.json' with { type: 'json' };

// GitHub Pages（プロジェクトページ）で公開する
// リポジトリ名を変えたら base も合わせる（scripts/convert-from-zenn.mjs の BASE も）
export default defineConfig({
  site: 'https://kwaka1208.github.io',
  base: '/books',
  integrations: [
    starlight({
      title: 'kwaka1208 の本',
      description: 'Zennで公開しているプログラミング・ITの入門書をまとめたサイトです。',
      defaultLocale: 'root',
      locales: { root: { label: '日本語', lang: 'ja' } },
      customCss: ['./src/styles/custom.css'],
      plugins: [
        // 本ごとにサイドバーを切り替える
        starlightSidebarTopics(
          books.map((book) => ({
            id: book.slug,
            label: book.title,
            link: `/${book.slug}/`,
            items: [{ autogenerate: { directory: book.slug } }],
          })),
          { exclude: ['/', '/index'] },
        ),
      ],
    }),
  ],
});
