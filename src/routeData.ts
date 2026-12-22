// ページごとに <head> の情報を整える（検索エンジン・SNS・AI 向け）
//
// OGP 画像（SNS でシェアされたときの画像）
// - 本のページ（表紙・各章）: その本の表紙と同じデザインの画像 public/og/<本>.png
// - それ以外（トップページなど）: サイト全体の画像 public/og/site.png
// 画像は scripts/build-og.mjs で作る（元データの SVG は design/og/）
//
// <title>
// - トップページ: サイト名だけ（crossroads books）
// - 本の表紙ページ: 「本のタイトル | crossroads books」
// - 章のページ: 「章のタイトル | 本のタイトル | crossroads books」
//
// 説明文（meta description・og:description）
// - トップページ: src/data/site.json の description
// - 本の表紙ページ: src/data/books.json の summary
// - 章のページ: フロントマターの description、なければ本文の最初の段落（src/utils/seo.ts）
//
// 構造化データ（JSON-LD）: 本（Book）・章（Article）・パンくずリストなど（src/utils/seo.ts）
//
// 公開前の本（books.json の published が false）のページには noindex を付け、サイト内検索の対象から外す
// Rookie Quest の教員用ガイド（src/data/northwind.ts）も同じ。こちらは nofollow も付ける
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
import { COVERS } from '@/data/covers';
import { STAFF_PATH } from '@/data/northwind';
import { SITE, chapterDescription, findBook, structuredData } from '@/utils/seo';

type Head = App.Locals['starlightRoute']['head'];

export const onRequest = defineRouteMiddleware(async (context) => {
  const route = context.locals.starlightRoute;
  const { id, entry, head } = route;
  const found = findBook(id);
  const book = found && found.slug in COVERS ? found : undefined;
  const isCover = book !== undefined && id === book.slug;

  const image = new URL(`/og/${book ? book.slug : 'site'}.png`, context.site).href;
  const alt = book ? `${book.title}（${SITE.title}）` : `${SITE.title}：プログラミング・ITの入門書`;

  // <title>
  const title = head.find((item) => item.tag === 'title');
  if (title) {
    if (id === '') title.content = SITE.title;
    else if (isCover) title.content = `${book.title} | ${SITE.title}`;
    else if (book) title.content = `${entry.data.title} | ${book.title} | ${SITE.title}`;
  }

  // 説明文
  let description: string | undefined;
  if (id === '') description = SITE.description;
  else if (isCover) description = book.summary;
  else if (book) description = chapterDescription(book, entry);
  if (description) setDescription(head, description);

  head.push(
    { tag: 'meta', attrs: { property: 'og:image', content: image } },
    { tag: 'meta', attrs: { property: 'og:image:width', content: '1200' } },
    { tag: 'meta', attrs: { property: 'og:image:height', content: '630' } },
    { tag: 'meta', attrs: { property: 'og:image:alt', content: alt } },
    { tag: 'meta', attrs: { name: 'twitter:image', content: image } },
  );

  // 公開前の本は、検索エンジンにもサイト内検索（Pagefind）にも出さない
  if (found && !found.published) {
    head.push({ tag: 'meta', attrs: { name: 'robots', content: 'noindex' } });
    entry.data.pagefind = false;
  }

  // Rookie Quest の教員用ガイド（答えが書かれている）は、検索エンジンにもサイト内検索にも出さない
  if (id === STAFF_PATH || id.startsWith(`${STAFF_PATH}/`)) {
    head.push({ tag: 'meta', attrs: { name: 'robots', content: 'noindex, nofollow' } });
    entry.data.pagefind = false;
  }

  // 構造化データ（404 など、本でもトップでもないページには入れない）
  if (id === '' || book) {
    const data = await structuredData(id, {
      title: entry.data.title,
      description: description ?? SITE.description,
      image,
    });
    head.push({
      tag: 'script',
      attrs: { type: 'application/ld+json' },
      // 本文に </script> があっても途切れないように < をエスケープする
      content: JSON.stringify(data).replace(/</g, '\\u003c'),
    });
  }
});

/** meta description と og:description を差し替える（なければ追加する） */
function setDescription(head: Head, content: string) {
  const targets = [
    { key: 'name', value: 'description' },
    { key: 'property', value: 'og:description' },
  ] as const;
  for (const { key, value } of targets) {
    const item = head.find((h) => h.tag === 'meta' && h.attrs?.[key] === value);
    if (item?.attrs) item.attrs.content = content;
    else head.push({ tag: 'meta', attrs: { [key]: value, content } });
  }
}
