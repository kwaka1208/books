// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// GitHub Pages（プロジェクトページ）で公開する
// 独自ドメインに切り替えるときは site を変更し、base を削除して public/CNAME を置く
export default defineConfig({
  site: 'https://kwaka1208.github.io',
  base: '/react-2048-tutorial',
  integrations: [
    starlight({
      title: '「2048」ゲーム開発ではじめる React.js + TypeScript',
      description:
        '人気パズルゲーム「2048」の開発を通じて、React.jsとTypeScriptの基本を学ぶ初心者向けチュートリアルです。',
      defaultLocale: 'root',
      locales: { root: { label: '日本語', lang: 'ja' } },
      sidebar: [
        { label: 'チュートリアル', items: [{ autogenerate: { directory: 'chapters' } }] },
      ],
    }),
  ],
});
