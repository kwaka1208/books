// AI 向けに、すべての本の本文を Markdown のまま 1 つのテキストにまとめる
// 目次だけなら /llms.txt
import type { APIRoute } from 'astro';
import books from '@/data/books.json';
import { SITE, bookUrl, getChapters } from '@/utils/seo';

export const GET: APIRoute = async () => {
  const chapters = await getChapters();
  const parts = [`# ${SITE.title}`, '', `> ${SITE.description}`, '', `運営: ${SITE.publisher.name}（${SITE.publisher.url}）`];
  for (const book of books) {
    parts.push('', '---', '', `# ${book.title}`, '', `URL: ${bookUrl(book.slug)}`, '', book.summary);
    for (const c of chapters.get(book.slug) ?? []) {
      parts.push('', `## ${c.title}`, '', `URL: ${c.url}`, '', c.body.trim());
    }
  }
  return new Response(`${parts.join('\n')}\n`, {
    headers: { 'Content-Type': 'text/plain; charset=utf-8' },
  });
};
