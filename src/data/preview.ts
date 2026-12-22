// 下書きも含めた、すべての本の一覧ページ（自分の確認用）の URL
//
// https://books.crssrds.jp/<PREVIEW_PATH>/ に作られる（src/pages/[preview].astro）
// この文字列を変えて公開し直すと URL が変わり、前の URL は見られなくなる
// - 使える文字は、半角の英小文字・数字・ハイフン
// - 本のスラッグ（books.json の slug）と同じ文字列にはしない
//
// どこからもリンクせず、noindex を付け、サイトマップ・サイト内検索・llms.txt にも載せない。
// ただし、URL を知っている人は誰でも見られる（パスワードで守っているわけではない）
export const PREVIEW_PATH = 'drafts-a61f84f6ed48';
