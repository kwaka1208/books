// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import starlightSidebarTopics from 'starlight-sidebar-topics';
import books from './src/data/books.json' with { type: 'json' };
import site from './src/data/site.json' with { type: 'json' };

// GitHub Pages に独自ドメインで公開する（ドメインは Settings → Pages の Custom domain で設定）
export default defineConfig({
  site: site.url,
  integrations: [
    starlight({
      title: site.title,
      description: site.description,
      defaultLocale: 'root',
      locales: { root: { label: '日本語', lang: 'ja' } },
      customCss: ['./src/styles/custom.css'],
      // ページごとに OGP 画像を設定する
      routeMiddleware: './src/routeData.ts',
      // 左メニューは読んでいる本の目次だけにする
      components: { Sidebar: './src/components/Sidebar.astro' },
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
