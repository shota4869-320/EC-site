# EC Site Backend

FastAPI + SQLAlchemy (SQLite) 製のECサイトAPI。フロントエンドは別ディレクトリの [`frontend/`](../frontend/README.md) にあり、CORS経由で連携します。

## セットアップ

```bash
cd backend
python -m venv .venv
.venv/Scripts/activate   # Windows
pip install -r requirements.txt
```

## 起動

```bash
uvicorn app.main:app --reload
```

起動後、APIは http://127.0.0.1:8000/api で待ち受けます。DBファイル(`ec_site.db`)は初回起動時に自動作成され、商品データも自動シードされます。画面を確認するには [`frontend/`](../frontend/README.md) を別途起動してください。

## CORS

デフォルトでは `http://localhost:*` / `http://127.0.0.1:*` からのアクセスのみ許可しています(ローカル開発用)。本番でフロントエンドを別ドメインにデプロイする場合は、環境変数 `EC_SITE_ALLOWED_ORIGINS` にカンマ区切りでオリジンを指定してください。

```bash
export EC_SITE_ALLOWED_ORIGINS="https://ec-site.example.com"
```

## テスト

```bash
pytest
```

## 主なAPI

- `POST /api/auth/register` / `POST /api/auth/login` / `POST /api/auth/logout` / `GET /api/auth/me`
- `GET /api/products/` / `GET /api/products/{id}`
- `GET /api/cart/` / `POST /api/cart/add` / `PATCH /api/cart/items/{product_id}` / `DELETE /api/cart/items/{product_id}`
- `POST /api/orders/checkout` / `GET /api/orders/` / `GET /api/orders/{id}`

認証はBearerトークン方式(`Authorization: Bearer <token>`)。カート・注文系のAPIはログインが必須です。
