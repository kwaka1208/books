// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// 公開先が決まったら site（と必要なら base）を設定する
export default defineConfig({
  // site: 'https://example.com',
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
