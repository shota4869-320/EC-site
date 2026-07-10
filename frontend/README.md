# EC Site Frontend

素のHTML/CSS/JavaScriptで作られたECサイトの画面です。[`backend/`](../backend/README.md) のAPIをCORS経由で呼び出します。ビルド不要・フレームワーク不要なので、そのまま任意の静的ホスティング(Vercel, Netlify, GitHub Pagesなど)にデプロイできます。

## 構成

```
frontend/
  index.html      商品一覧
  login.html      ログイン
  register.html   新規登録
  cart.html       カート
  orders.html     注文履歴
  css/style.css
  js/
    config.js     APIのベースURL設定
    api.js        fetchラッパー(トークン管理含む)
    common.js     ヘッダー・ログイン状態・カートバッジ
    products.js / cart.js / auth.js / orders.js
```

## 起動(ローカル開発)

事前に [`backend/`](../backend/README.md) を起動しておいてください(デフォルトで http://127.0.0.1:8000 )。

```bash
cd frontend
python serve.py
```

http://127.0.0.1:5500 で画面が開きます。ポートは環境変数 `PORT` で変更可能です。

## APIの接続先を変える

`js/config.js` の `API_BASE` を、接続したいバックエンドのURLに書き換えてください。

```js
const API_BASE = "http://127.0.0.1:8000/api";
```

本番デプロイ時は、バックエンドを別ドメインにホストした場合のURL(例: `https://api.example.com/api`)に変更します。あわせてバックエンド側の `EC_SITE_ALLOWED_ORIGINS` にこのフロントエンドのオリジンを設定してください。
