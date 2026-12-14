// 検索エンジンと AI 向けの情報（説明文・構造化データ・本と章の一覧）を作る
// routeData.ts（各ページの <head>）と pages/llms*.txt.ts（AI 向けの目次）から使う
import { getCollection, type CollectionEntry } from 'astro:content';
import books from '@/data/books.json';
import site from '@/data/site.json';

export type Book = (typeof books)[number];
export type Chapter = {
  id: string;
  title: string;
  description: string;
  url: string;
  order: number;
  body: string;
};

export const SITE = site;

/**
 * 一覧に並べる本（books.json の published が true の本）
 * published が false の本も各ページは作られるので、URL を知っていれば読める。
 * トップページの一覧・llms.txt・構造化データの本の一覧・サイトマップ・サイト内検索には出さず、ページには noindex を付ける
 */
export const publishedBooks = books.filter((b) => b.published);

/** サイト内のパスを絶対 URL にする（末尾は / ） */
export const absoluteUrl = (path: string) => new URL(path, SITE.url).href;

export const bookUrl = (slug: string) => absoluteUrl(`/${slug}/`);

/** id（例: git-github-tutorial/commit）から本を探す。本でないページは undefined */
export const findBook = (id: string) => books.find((b) => b.slug === id.split('/')[0]);

/**
 * Markdown 本文から、説明文に使う最初の段落を取り出す
 * 見出し・コード・表・リスト・画像・注意書き（:::）は飛ばし、地の文だけを使う
 */
export function excerpt(body: string | undefined, max = 120): string {
  if (!body) return '';
  const text = body
    .replace(/^(```|~~~)[\s\S]*?^\1\s*$/gm, '') // コードブロック
    .replace(/^:::[\s\S]*?^:::\s*$/gm, '') // 注意書き
    .replace(/<!--[\s\S]*?-->/g, ''); // コメント

  const paragraphs = text
    .split(/\n\s*\n/)
    .map((p) =>
      p
        .split('\n')
        .map((line) => line.trim())
        // 見出し・表・画像・HTML・引用・リスト・区切り線・import の行は使わない
        .filter((line) => line && !/^(#|\||!\[|<|>|[-*+] |\d+\. |---|\*\*\*|import |export )/.test(line))
        .map(cleanInline)
        .join('')
        .trim(),
    )
    // 「次のとおりです：」のように、後ろのリストや表を指す段落は単独では意味が通らないので使わない
    .filter((p) => p && !/[：:]$/.test(p));

  // 「次のコマンドを入力してください」のように、後ろのコードや表を指す文は説明にならないので飛ばす
  let result = '';
  for (const p of paragraphs) {
    for (const sentence of p.match(/[^。！？]+[。！？]?/g) ?? []) {
      if (!POINTING.test(sentence)) result += sentence;
    }
    if (result.length >= 60) break;
  }
  return truncate(result.trim(), max);
}

const POINTING =
  /(以下|次)の(よう|とおり|通り|内容|コマンド|仕様|変更|手順|設定|こと|もの)|(書いて|書き換えて|入力して|実行して)ください|振り返ってみましょう/;

/** 1行分の Markdown の装飾を外して文字だけにする（`コード` の中の < > は残す） */
function cleanInline(line: string): string {
  return line
    .split(/(`[^`]*`)/)
    .map((part) =>
      part.startsWith('`') && part.endsWith('`') && part.length > 1
        ? part.slice(1, -1)
        : part
            .replace(/!\[[^\]]*\]\([^)]*\)/g, '') // 画像
            .replace(/\[([^\]]*)\]\([^)]*\)/g, '$1') // リンクは文字だけ残す
            .replace(/<[^>]+>/g, '')
            .replace(/(\*\*|__)(.+?)\1/g, '$2')
            .replace(/(^|[^\w*])\*([^*]+)\*/g, '$1$2'),
    )
    .join('')
    .replace(/\*\*/g, '')
    .replace(/\s{2,}/g, ' ');
}

/** 文の切れ目（。）でなるべく切り、長すぎるときは … で終える */
export function truncate(text: string, max = 120): string {
  if (text.length <= max) return text;
  const cut = text.slice(0, max);
  const end = cut.lastIndexOf('。');
  return end >= 50 ? cut.slice(0, end + 1) : `${cut.slice(0, max - 1)}…`;
}

/** 章のページの説明文（フロントマターの description があればそれを使う） */
export function chapterDescription(book: Book, entry: CollectionEntry<'docs'>): string {
  if (entry.data.description) return entry.data.description;
  const text = excerpt(entry.body);
  if (text) return text;
  return truncate(`『${book.title}』の「${entry.data.title}」の章です。${book.summary}`);
}

let chaptersCache: Promise<Map<string, Chapter[]>> | undefined;

/** 本ごとの章の一覧（表紙ページを除き、サイドバーの順） */
export function getChapters(): Promise<Map<string, Chapter[]>> {
  chaptersCache ??= (async () => {
    const entries = await getCollection('docs');
    const map = new Map<string, Chapter[]>();
    for (const book of books) {
      const chapters = entries
        .filter((e) => e.id.startsWith(`${book.slug}/`))
        .map((e) => ({
          id: e.id,
          title: e.data.title,
          description: chapterDescription(book, e),
          url: absoluteUrl(`/${e.id}/`),
          order: e.data.sidebar.order ?? Number.MAX_SAFE_INTEGER,
          body: e.body ?? '',
        }))
        .sort((a, b) => a.order - b.order);
      map.set(book.slug, chapters);
    }
    return map;
  })();
  return chaptersCache;
}

// ---- 構造化データ（JSON-LD） ----

// 運営会社と代表者は crssrds.jp の構造化データと同じ @id で指す。
// 名前・ロゴ・sameAs も site.json の publisher に crssrds.jp（src/config/site.ts）と同じものを書き、
// 同じ会社・同じ人だと AI や検索エンジンが結びつけられるようにする
const ORGANIZATION_ID = `${SITE.publisher.url}#organization`;
const FOUNDER_ID = `${SITE.publisher.url}#founder`;
const WEBSITE_ID = `${absoluteUrl('/')}#website`;
const bookId = (slug: string) => `${bookUrl(slug)}#book`;

const { founder: founderData, ...publisher } = SITE.publisher;

const organization = {
  '@type': 'Organization',
  '@id': ORGANIZATION_ID,
  ...publisher,
  founder: { '@id': FOUNDER_ID },
};

const founder = {
  '@type': 'Person',
  '@id': FOUNDER_ID,
  ...founderData,
  worksFor: { '@id': ORGANIZATION_ID },
};

const website = {
  '@type': 'WebSite',
  '@id': WEBSITE_ID,
  name: SITE.title,
  url: absoluteUrl('/'),
  description: SITE.description,
  inLanguage: 'ja',
  publisher: { '@id': ORGANIZATION_ID },
};

function bookNode(book: Book, chapters: Chapter[], image: string) {
  return {
    '@type': 'Book',
    '@id': bookId(book.slug),
    name: book.title,
    description: book.summary,
    url: bookUrl(book.slug),
    image,
    inLanguage: 'ja',
    bookFormat: 'https://schema.org/EBook',
    isAccessibleForFree: true,
    keywords: book.topics.join(', '),
    author: { '@id': ORGANIZATION_ID },
    publisher: { '@id': ORGANIZATION_ID },
    isPartOf: { '@id': WEBSITE_ID },
    hasPart: chapters.map((c, i) => ({
      '@type': 'Chapter',
      name: c.title,
      url: c.url,
      position: i + 1,
    })),
  };
}

function breadcrumb(items: { name: string; url: string }[]) {
  return {
    '@type': 'BreadcrumbList',
    itemListElement: items.map((item, i) => ({
      '@type': 'ListItem',
      position: i + 1,
      name: item.name,
      item: item.url,
    })),
  };
}

/** ページの JSON-LD（@graph）を作る */
export async function structuredData(
  id: string,
  { title, description, image }: { title: string; description: string; image: string },
) {
  const book = findBook(id);
  const graph: object[] = [organization, founder, website];

  if (!book) {
    if (id === '') {
      graph.push({
        '@type': 'ItemList',
        name: `${SITE.title} の本`,
        itemListElement: publishedBooks.map((b, i) => ({
          '@type': 'ListItem',
          position: i + 1,
          url: bookUrl(b.slug),
          name: b.title,
        })),
      });
    }
    return { '@context': 'https://schema.org', '@graph': graph };
  }

  const chapters = (await getChapters()).get(book.slug) ?? [];
  graph.push(bookNode(book, chapters, image));
  const crumbs = [
    { name: SITE.title, url: absoluteUrl('/') },
    { name: book.title, url: bookUrl(book.slug) },
  ];

  const index = chapters.findIndex((c) => c.id === id);
  if (index >= 0) {
    const chapter = chapters[index];
    graph.push({
      '@type': ['Article', 'Chapter'],
      '@id': `${chapter.url}#chapter`,
      headline: title,
      name: title,
      description,
      url: chapter.url,
      image,
      inLanguage: 'ja',
      position: index + 1,
      isPartOf: { '@id': bookId(book.slug) },
      author: { '@id': ORGANIZATION_ID },
      publisher: { '@id': ORGANIZATION_ID },
      mainEntityOfPage: chapter.url,
    });
    crumbs.push({ name: title, url: chapter.url });
  }

  graph.push(breadcrumb(crumbs));
  return { '@context': 'https://schema.org', '@graph': graph };
}
