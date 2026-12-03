// ページごとに OGP 画像（SNS でシェアされたときの画像）を設定する
// - 本のページ（表紙・各章）: その本の表紙と同じデザインの画像 public/og/<本>.png
// - それ以外（トップページなど）: サイト全体の画像 public/og/site.png
// 画像は scripts/build-og.mjs で作る（元データの SVG は design/og/）
// og:title も、本のページ（表紙・各章）では「本のタイトル | crossroads books」にする
// （トップページなどはサイト名のまま）
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
import { COVERS } from '@/data/covers';
import books from '@/data/books.json';

export const onRequest = defineRouteMiddleware((context) => {
  const route = context.locals.starlightRoute;
  const slug = route.id.split('/')[0];
  const book = slug in COVERS ? books.find((b) => b.slug === slug) : undefined;

  const image = new URL(`/og/${book ? slug : 'site'}.png`, context.site);
  const alt = book ? `${book.title}（crossroads books）` : 'crossroads books：プログラミング・ITの入門書';

  if (book) {
    const ogTitle = route.head.find((item) => item.tag === 'meta' && item.attrs?.property === 'og:title');
    if (ogTitle?.attrs) ogTitle.attrs.content = `${book.title} | crossroads books`;
  }

  route.head.push(
    { tag: 'meta', attrs: { property: 'og:image', content: image.href } },
    { tag: 'meta', attrs: { property: 'og:image:width', content: '1200' } },
    { tag: 'meta', attrs: { property: 'og:image:height', content: '630' } },
    { tag: 'meta', attrs: { property: 'og:image:alt', content: alt } },
    { tag: 'meta', attrs: { name: 'twitter:image', content: image.href } },
  );
});
