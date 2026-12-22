// 本文の外部リンク（http:// か https:// で始まり、サイトの外を指すもの）を、新しいタブで開くようにする
// target="_blank" と rel="noopener noreferrer" を付ける
// Astro 7 の Markdown 処理（Sätteri）の hast プラグイン。astro.config.mjs の markdown.processor で使う
export default function externalLinks({ site } = {}) {
  const siteHost = site ? new URL(site).host : null;

  const isExternal = (href) => {
    if (typeof href !== 'string' || !/^https?:\/\//i.test(href)) return false;
    try {
      return new URL(href).host !== siteHost;
    } catch {
      return false;
    }
  };

  return {
    name: 'external-links',
    element: {
      filter: ['a'],
      visit(node, ctx) {
        if (!isExternal(node.properties?.href)) return;
        ctx.setProperty(node, 'target', '_blank');
        ctx.setProperty(node, 'rel', ['noopener', 'noreferrer']);
      },
    },
  };
}
