// ページごとに OGP 画像（SNS でシェアされたときの画像）を設定する
// - 本のページ（表紙・各章）: その本の表紙と同じデザインの画像 public/og/<本>.png
// - それ以外（トップページなど）: サイト全体の画像 public/og/site.png
// 画像は scripts/build-og.mjs で作る（元データの SVG は design/og/）
// あわせて <title> を整える
// - トップページ: サイト名だけ（crossroads books）
// - 本のページ（表紙・各章）: 「本のタイトル | crossroads books」
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
import { COVERS } from '@/data/covers';
import books from '@/data/books.json';

const SITE_TITLE = 'crossroads books';

export const onRequest = defineRouteMiddleware((context) => {
  const route = context.locals.starlightRoute;
  const slug = route.id.split('/')[0];
  const book = slug in COVERS ? books.find((b) => b.slug === slug) : undefined;

  const image = new URL(`/og/${book ? slug : 'site'}.png`, context.site);
  const alt = book ? `${book.title}（crossroads books）` : 'crossroads books：プログラミング・ITの入門書';

  const title = route.head.find((item) => item.tag === 'title');
  if (title) {
    if (route.id === '') title.content = SITE_TITLE;
    else if (book) title.content = `${book.title} | ${SITE_TITLE}`;
  }

  route.head.push(
    { tag: 'meta', attrs: { property: 'og:image', content: image.href } },
    { tag: 'meta', attrs: { property: 'og:image:width', content: '1200' } },
    { tag: 'meta', attrs: { property: 'og:image:height', content: '630' } },
    { tag: 'meta', attrs: { property: 'og:image:alt', content: alt } },
    { tag: 'meta', attrs: { name: 'twitter:image', content: image.href } },
  );
});
