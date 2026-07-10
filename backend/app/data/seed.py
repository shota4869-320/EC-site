from sqlalchemy.orm import Session

from app import models

INITIAL_PRODUCTS = [
    {"name": "りんご", "description": "青森県産、甘みと酸味のバランスが良い定番りんご。", "price": 300, "stock": 50, "category": "フルーツ", "color": "#e11d48"},
    {"name": "バナナ", "description": "フィリピン産、朝食にぴったりの食べやすい一房。", "price": 198, "stock": 80, "category": "フルーツ", "color": "#eab308"},
    {"name": "みかん", "description": "和歌山県産、皮が薄くジューシーな早生みかん。", "price": 350, "stock": 40, "category": "フルーツ", "color": "#f97316"},
    {"name": "キャベツ", "description": "群馬県産、みずみずしくサラダにも炒め物にも最適。", "price": 198, "stock": 30, "category": "野菜", "color": "#65a30d"},
    {"name": "にんじん", "description": "北海道産、甘みが強く煮物にもぴったりの人参。", "price": 128, "stock": 60, "category": "野菜", "color": "#fb923c"},
    {"name": "じゃがいも", "description": "北海道産男爵いも、ホクホク食感が魅力。", "price": 258, "stock": 45, "category": "野菜", "color": "#a16207"},
    {"name": "牛乳 1L", "description": "北海道産生乳100%使用の成分無調整牛乳。", "price": 248, "stock": 25, "category": "飲料", "color": "#e2e8f0"},
    {"name": "オレンジジュース 1L", "description": "果汁100%、濃縮還元のオレンジジュース。", "price": 298, "stock": 20, "category": "飲料", "color": "#f59e0b"},
    {"name": "ポテトチップス", "description": "うすしお味、パリッとした食感が人気のスナック菓子。", "price": 158, "stock": 70, "category": "お菓子", "color": "#facc15"},
    {"name": "チョコレート", "description": "カカオ香る濃厚なミルクチョコレート。", "price": 128, "stock": 90, "category": "お菓子", "color": "#78350f"},
    {"name": "食パン 6枚切", "description": "ふんわりもちもち食感の毎日食べたい食パン。", "price": 168, "stock": 35, "category": "パン", "color": "#fde68a"},
    {"name": "トイレットペーパー 12ロール", "description": "長持ちシングルタイプ、家庭の必需品。", "price": 498, "stock": 15, "category": "日用品", "color": "#94a3b8"},
]


def seed_products(db: Session) -> None:
    if db.query(models.Product).count() > 0:
        return
    for data in INITIAL_PRODUCTS:
        db.add(models.Product(**data))
    db.commit()
