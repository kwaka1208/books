// Zenn リポジトリの本（books/）を Starlight のドキュメントに変換する
// 使い方: node scripts/convert-from-zenn.mjs <Zennリポジトリのパス>
//
// - 取り込む本は scripts/books.json の順番どおり
// - 各本は src/content/docs/<本のスラッグ>/ に出力し、URL は /<base>/<本のスラッグ>/<章>/ になる
// - 本の一覧（タイトル・概要・タグ）は src/data/books.json に書き出し、サイドバーとトップページから参照する
import { readFileSync, writeFileSync, mkdirSync, rmSync, copyFileSync, existsSync } from 'node:fs';
import { join, dirname, relative } from 'node:path';
import { parse } from 'yaml';

const zennRoot = process.argv[2];
if (!zennRoot) {
  console.error('usage: node scripts/convert-from-zenn.mjs <zenn-repo-dir>');
  process.exit(1);
}

const BASE = '/books'; // astro.config.mjs の base と合わせる
const bookSlugs = JSON.parse(readFileSync('scripts/books.json', 'utf8'));
const docsDir = 'src/content/docs';
const assetsDir = 'src/assets';

const chapterSlug = (name) => name.replace(/^\d+[a-z]?_/, '');

// 先に全冊の設定を読む（本どうしのリンクを書き換えるため）
const books = bookSlugs.map((slug) => {
  const config = parse(readFileSync(join(zennRoot, 'books', slug, 'config.yaml'), 'utf8'));
  return { slug, config };
});
const bookTitle = Object.fromEntries(books.map((b) => [b.slug, b.config.title]));

// Zenn の本への URL をサイト内のパスに置き換える（取り込んでいない本はそのまま）
function localizeZennUrl(url) {
  const m = url.match(/^https:\/\/zenn\.dev\/kwaka1208\/books\/([^/\s)]+)(?:\/viewer\/([^/\s)#]+))?\/?$/);
  if (!m || !bookTitle[m[1]]) return null;
  return `${BASE}/${m[1]}/${m[2] ? chapterSlug(m[2]) + '/' : ''}`;
}

function convertBody(body, { book, outFile }) {
  const stack = []; // 開いている ::: ブロックの種類
  let fence = null;
  return body
    .split('\n')
    .flatMap((line) => {
      // コードブロック内はそのまま（タイトル付きの開始行だけ変換）
      const f = line.match(/^(\s*)(`{3,}|~{3,})(.*)$/);
      if (f) {
        if (!fence) {
          fence = f[2];
          const [lang, ...title] = f[3].split(':');
          if (title.length) return `${f[1]}${f[2]}${lang || 'txt'} title=${JSON.stringify(title.join(':'))}`;
          return line;
        }
        if (f[2].startsWith(fence) && f[3].trim() === '') fence = null;
        return line;
      }
      if (fence) return line;

      // Zenn のメッセージ・アコーディオン → Starlight の asides / <details>
      let m;
      if ((m = line.match(/^:{3,}message(\s+alert)?\s*$/))) {
        stack.push('aside');
        return m[1] ? ':::caution' : ':::note';
      }
      if ((m = line.match(/^:{3,}details\s+(.+)$/))) {
        stack.push('details');
        return ['<details>', `<summary>${m[1].trim()}</summary>`, ''];
      }
      if (/^:{3,}\s*$/.test(line) && stack.length) {
        return stack.pop() === 'details' ? ['', '</details>'] : ':::';
      }

      // 画像: /images/... → src/assets/images/... へコピーして相対パスで参照
      line = line.replace(/!\[([^\]]*)\]\((\/images\/[^)\s]+)(?:\s+=(\d+)x\d*)?\)/g, (_, alt, src, width) => {
        const from = join(zennRoot, src);
        const to = join(assetsDir, src);
        mkdirSync(dirname(to), { recursive: true });
        copyFileSync(from, to);
        const rel = relative(dirname(outFile), to);
        const img = `![${alt}](${rel})`;
        // Zenn の幅指定（=300x）はクラスで再現する
        return width ? `<div class="zenn-img" style="--zenn-img-width: ${width}px">\n\n${img}\n\n</div>` : img;
      });

      // URLだけの行（Zenn ではリンクカード）
      if ((m = line.trim().match(/^(https?:\/\/\S+)$/))) {
        const local = localizeZennUrl(m[1]);
        if (local) {
          const slug = local.split('/')[2];
          return `[${bookTitle[slug]}](${local})`;
        }
        return `<${m[1]}>`;
      }

      // 文中の Zenn の本へのリンク
      line = line.replace(/\]\((https:\/\/zenn\.dev\/kwaka1208\/books\/[^)\s]+)\)/g, (all, url) => {
        const local = localizeZennUrl(url);
        return local ? `](${local})` : all;
      });
      return line;
    })
    .join('\n');
}

rmSync(join(assetsDir, 'images'), { recursive: true, force: true });
const catalog = [];

for (const { slug, config } of books) {
  const srcDir = join(zennRoot, 'books', slug);
  const outDir = join(docsDir, slug);
  rmSync(outDir, { recursive: true, force: true });
  mkdirSync(outDir, { recursive: true });

  // 表紙
  let cover = null;
  if (existsSync(join(srcDir, 'cover.png'))) {
    mkdirSync(join(assetsDir, 'covers'), { recursive: true });
    copyFileSync(join(srcDir, 'cover.png'), join(assetsDir, 'covers', `${slug}.png`));
    cover = `${slug}.png`;
  }

  // 本の表紙ページ
  const first = chapterSlug(config.chapters[0]);
  writeFileSync(
    join(outDir, 'index.mdx'),
    `---
title: ${JSON.stringify(config.title)}
description: ${JSON.stringify(config.summary ?? '')}
sidebar:
  order: 0
  label: この本について
prev: false
---

import BookCover from '@/components/BookCover.astro';

<BookCover slug="${slug}" start="${first}" />
`,
  );

  config.chapters.forEach((chapter, i) => {
    const md = readFileSync(join(srcDir, `${chapter}.md`), 'utf8').replace(/\r\n/g, '\n');
    const fm = md.match(/^---\n([\s\S]*?)\n---\n/);
    const { title } = parse(fm[1]);
    const outFile = join(outDir, `${chapterSlug(chapter)}.md`);
    const body = convertBody(md.slice(fm[0].length), { book: slug, outFile });
    // 前後リンクが別の本にまたがらないよう、最終章は「次へ」を出さない
    const last = i === config.chapters.length - 1 ? 'next: false\n' : '';
    writeFileSync(outFile, `---\ntitle: ${JSON.stringify(title)}\nsidebar:\n  order: ${i + 1}\n${last}---\n${body}`);
  });

  catalog.push({
    slug,
    title: config.title,
    summary: config.summary ?? '',
    topics: config.topics ?? [],
    cover,
    chapters: config.chapters.length,
  });
  console.log(`${slug}: ${config.chapters.length} chapters`);
}

mkdirSync('src/data', { recursive: true });
writeFileSync('src/data/books.json', JSON.stringify(catalog, null, 2) + '\n');
