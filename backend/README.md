# EC Site Backend

FastAPI + SQLAlchemy (SQLite) 製のECサイトAPI。フロントエンド(`app/static`配下の素のHTML/CSS/JS)も同じサーバーから配信します。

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

起動後、ブラウザで http://127.0.0.1:8000/ を開くと商品一覧ページが表示されます。DBファイル(`ec_site.db`)は初回起動時に自動作成され、商品データも自動シードされます。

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
