import os

DATABASE_URL = os.environ.get("EC_SITE_DATABASE_URL", "sqlite:///./ec_site.db")
SESSION_TTL_DAYS = int(os.environ.get("EC_SITE_SESSION_TTL_DAYS", "7"))

# 本番でフロントエンドを配信するオリジンをカンマ区切りで指定 (例: https://ec-site.example.com)
ALLOWED_ORIGINS = [
    origin.strip()
    for origin in os.environ.get("EC_SITE_ALLOWED_ORIGINS", "").split(",")
    if origin.strip()
]
