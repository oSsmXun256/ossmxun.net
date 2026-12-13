# [お刺身くんのホームページ](https://ossmxun.net/)

アカウント、制作物、連絡先を紹介する静的サイトです。ページは [index.html](index.html) と [contact.html](contact.html) にあります。

## ローカルプレビュー

リポジトリのルートで HTTP サーバーを起動し、[localhost:8000](http://localhost:8000/) を開きます。Python を使う場合は次のコマンドで起動できます。

```sh
python -m http.server 8000
```

## スタイルとスクリプト

| 用途 | ファイル |
| --- | --- |
| 通常ページとエラーページのレイアウト | [mina-site.css](mina-site.css)、[mina-error.css](mina-error.css) |
| MinaUI v0.2.0 のカードとレイアウト | [minaui.css](minaui.css)、[minaui.js](minaui.js) |
| ページごとに追加するオプション | [minaui.glass.js](minaui.glass.js)、[minaui-aqua-compat.css](minaui-aqua-compat.css) |
