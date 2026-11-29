"""
データベースモデル定義モジュール (apps/models.py)

【概要】
ブログ記事データを管理する SQLAlchemy のモデルクラス (Blogpost) を定義します。
"""

from datetime import datetime
from apps.app import db  # app.py で作成した db インスタンスをインポート


class Blogpost(db.Model):
    """
    ブログ投稿テーブル (posted) のモデル定義
    """
    __tablename__ = "posted"

    # 主キー (投稿記事ID・自動連番)
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    # 記事タイトル (最大200文字・必須)
    title = db.Column(db.String(200), nullable=False)

    # 記事本文 (テキスト型・必須)
    contents = db.Column(db.Text, nullable=False)

    # 投稿日 (デフォルトで今日の日付を自動設定)
    create_at = db.Column(db.Date, default=datetime.today())
    
    