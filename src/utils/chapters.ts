// 章と節: 1ファイルを1節とし、いくつかの節をまとめて1章にする
//
// - 章は「章見出しのページ」（フロントマターに chapterHeading: true を書いたページ）で始まる
// - サイドバーの並び順（sidebar.order）で、章見出しのページのあとに並ぶページが、次の章見出しの手前までその章の節になる
// - 最初の章見出しより前のページ（表紙ページ「この本について」など）は、どの章にも入れずにそのまま並べる
// - 章見出しのページがない本は、これまでどおり、すべてのページを1列に並べる
// - 左メニューでは、章の名前（クリックで章見出しのページへ）の横の ▶ で、章ごとに節を開け閉めできる
// - 章見出しのページの本文の下には、その章の節の一覧が自動で入る（components/MarkdownContent.astro）
//
// 使う場所: components/Sidebar.astro（左メニュー）・components/MarkdownContent.astro（章の一覧）
import { getCollection } from 'astro:content';
import type { StarlightRouteData } from '@astrojs/starlight/route-data';

type SidebarEntry = StarlightRouteData['sidebar'][number];
export type SidebarLink = Extract<SidebarEntry, { type: 'link' }>;
type SidebarGroup = Extract<SidebarEntry, { type: 'group' }>;

/** 章: 章見出しのページへのリンクと、その章の節 */
export type ChapterItem = {
  type: 'chapter';
  heading: SidebarLink;
  entries: NavItem[];
  /** 章見出しか、章の節のどれかを開いているか */
  hasCurrent: boolean;
  /** 開け閉めの状態を覚えておくための通し番号（サイドバーの上から順） */
  index: number;
};

/** フォルダから自動で作られるグループ（Starlight のもの。いまの本では使っていない） */
export type GroupItem = Omit<SidebarGroup, 'entries'> & {
  entries: NavItem[];
  hasCurrent: boolean;
  index: number;
};

export type NavItem = SidebarLink | ChapterItem | GroupItem;

let headingPathsCache: Promise<Set<string>> | undefined;

/** 章見出しのページのパス（例: /firebase-hondana/publish）の一覧 */
function getHeadingPaths(): Promise<Set<string>> {
  headingPathsCache ??= getCollection('docs').then(
    (entries) => new Set(entries.filter((e) => e.data.chapterHeading).map((e) => `/${e.id}`)),
  );
  return headingPathsCache;
}

/** リンク先をページの id（例: firebase-hondana/publish）にする */
export function hrefToId(href: string): string {
  const base = import.meta.env.BASE_URL.replace(/\/$/, '');
  return decodeURI(href.slice(base.length)).replace(/^\/|\/$/g, '');
}

/** サイドバーの項目を、章見出しのページで章ごとにまとめる */
export async function groupByChapter(sidebar: SidebarEntry[]): Promise<NavItem[]> {
  const headings = await getHeadingPaths();
  let counter = 0;

  const walk = (entries: SidebarEntry[]): NavItem[] => {
    const result: NavItem[] = [];
    let chapter: ChapterItem | undefined;
    for (const entry of entries) {
      if (entry.type === 'link' && headings.has(`/${hrefToId(entry.href)}`)) {
        chapter = { type: 'chapter', heading: entry, entries: [], hasCurrent: entry.isCurrent, index: counter++ };
        result.push(chapter);
        continue;
      }
      let item: NavItem;
      if (entry.type === 'link') {
        item = entry;
      } else {
        const index = counter++;
        const children = walk(entry.entries);
        item = { ...entry, entries: children, hasCurrent: children.some(hasCurrent), index };
      }
      if (chapter) {
        chapter.entries.push(item);
        if (hasCurrent(item)) chapter.hasCurrent = true;
      } else {
        result.push(item);
      }
    }
    return result;
  };

  return walk(sidebar);
}

function hasCurrent(item: NavItem): boolean {
  return item.type === 'link' ? item.isCurrent : item.hasCurrent;
}

/** 章の節を、上から順に1列に並べる */
export function chapterLinks(items: NavItem[]): SidebarLink[] {
  return items.flatMap((item) =>
    item.type === 'link' ? [item] : [...(item.type === 'chapter' ? [item.heading] : []), ...chapterLinks(item.entries)],
  );
}
