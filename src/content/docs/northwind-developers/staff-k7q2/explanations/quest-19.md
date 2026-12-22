---
title: "Quest 19: The Release Desk の解説"
pagefind: false
sidebar: {"label": "19 The Release Desk"}
---


## このクエストで身につけたこと


リリースノート（CHANGELOG）と移行ガイドを読んで、古い起動方法と設定を新しい版に合わせました。


## ステージごとの解説

- ステージ 1（signal）：--fullscreen は 2.5.0 で Deprecated（非推奨。まだ使える）、3.0.0 で Removed（削除）になりました。<br>「予告 → 削除」の順に進むのが普通です。CHANGELOG には「Use --mode full instead」と、代わりの方法も書いてありました。
- ステージ 2（bridge）：beep は削除され、"sound": "on" に。font は font_size に名前が変わりました（BREAKING）。<br>ただ消すのではなく、「前と同じ動き」を保つように直すのがポイントです。
- ステージ 3（glider）：refresh は警告（DeprecationWarning）が出るだけで、今はまだ動きます。でも 4.0.0 で消えます。<br>移行ガイドには、単位が秒からミリ秒に変わったので ×1000 する、と書いてありました。<br>名前だけ変えると、画面が 0.03 秒ごとに更新されてしまいます。

## 覚えておきたい言葉


Added / Changed / Deprecated / Removed / Fixed / BREAKING（互換性がなくなる変更）


will be removed in 4.0.0（4.0.0 で削除予定） / renamed to ...（〜に名前が変わった） / Use ... instead.（代わりに〜を使う）


## 実際の開発では


メジャーバージョン（最初の数字）が上がるときは、更新の前に CHANGELOG を読みましょう。警告は「未来のエラー」です。


次は、あなたが Northwind Lunch v2.0 の CHANGELOG を書く番です。
