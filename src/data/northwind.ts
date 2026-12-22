// Northwind Developers と、Rookie Quest の教員用ガイドの場所
// - Northwind Developers（src/pages/northwind-developers/）: Rookie Quest に出てくる架空の会社のサイト。学習者が見る
// - 教員用ガイド（src/content/docs/<STAFF_PATH>/）: 台本・ヒント・攻略記録・解説など。答えが書かれている
//   わかりにくい名前にし、どこからもリンクしない。noindex, nofollow を付け、サイトマップ・サイト内検索・/llms.txt に載せない
//   場所は rookie-quest の build_site.py の STAFF_PATH と同じにする
// 中身はどちらも rookie-quest の build_site.py --books が書き出す（直接編集しない）
export const NORTHWIND_PATH = 'northwind-developers';
export const STAFF_PATH = `${NORTHWIND_PATH}/staff-k7q2`;
