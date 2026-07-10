import os

DATABASE_URL = os.environ.get("EC_SITE_DATABASE_URL", "sqlite:///./ec_site.db")
SESSION_TTL_DAYS = int(os.environ.get("EC_SITE_SESSION_TTL_DAYS", "7"))
