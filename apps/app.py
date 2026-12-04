"""
Flask Blog アプリケーション メインモジュール (app.py)

【概要】
Flask アプリケーションの初期化、設定ファイル (settings.py) の読み込み、
データベース連携 (SQLAlchemy / Flask-Migrate) の設定、および
各画面 (トップ、About、記事詳細、お問い合わせ) へのルーティングを行います。
"""

from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from sqlalchemy import select

# crud アプリのモジュール views.py から Blueprint「crud」をインポート
from apps.crud.views import crud
from apps import models

app = Flask(__name__)

# 設定ファイル（settings.py）を読み込む
app.config.from_pyfile("settings.py")

# SQLAlchemy と Migrate の初期化
db = SQLAlchemy(app)
migrate = Migrate(app, db)

# Flask オブジェクト（app）に Blueprint「crud」を登録
app.register_blueprint(crud)


@app.route("/")
def index():
    """トップページ (/) のルーティング"""
    # 記事レコードを id の降順（最新順）で取得するクエリ
    stmt = select(models.Blogpost).order_by(models.Blogpost.id.desc())
    entries = db.session.execute(stmt).scalars().all()

    # rows という変数名で index.html へデータを渡す
    return render_template("index.html", rows=entries)


@app.route("/about")
def about():
    """About ページ (/about) のルーティング"""
    return render_template("about.html")


@app.route("/post")
def post():
    """記事詳細 ページ (/post) のルーティング"""
    return render_template("post.html")


@app.route("/contact")
def contact():
    """お問い合わせ ページ (/contact) のルーティング"""
    return render_template("contact.html")
