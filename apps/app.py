"""
Flask Blog アプリケーション メインモジュール (app.py)

【概要】
Flask アプリケーションの初期化、設定ファイル (settings.py) の読み込み、
データベース連携 (SQLAlchemy / Flask-Migrate) の設定、および
各画面 (トップ、About、記事詳細、お問い合わせ) へのルーティングを行います。
"""

from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from sqlalchemy import select
from flask_paginate import Pagination, get_page_parameter
from flask_mailman import Mail

# crud アプリのモジュール views.py から Blueprint「crud」をインポート
from apps.crud.views import crud
from apps import models

from apps.contact.views import contact

app = Flask(__name__)

# 設定ファイル（settings.py）を読み込む
app.config.from_pyfile("settings.py")

# Flask-Mailman の初期化
mail = Mail(app)

# SQLAlchemy と Migrate の初期化
db = SQLAlchemy(app)
migrate = Migrate(app, db)

# Flask オブジェクト（app）に Blueprint「crud」を登録
app.register_blueprint(crud)

# Flask オブジェクト（app）に Blueprint「contact」を登録
app.register_blueprint(contact)


@app.route("/")
def index():
    """トップページ (/) のルーティング（ページネーション対応）"""
    # ① 記事レコードを id の降順で全件取得
    stmt = select(models.Blogpost).order_by(models.Blogpost.id.desc())
    entries = db.session.execute(stmt).scalars().all()

    # ② 現在のページ番号を取得（URLの ?page= の値。デフォルトは1ページ目）
    page = request.args.get(get_page_parameter(), type=int, default=1)

    # ③ 1ページあたり3件分のデータを切り出す（リストのスライス処理）
    per_page = 3
    start = (page - 1) * per_page
    end = start + per_page
    res = entries[start:end]

    # ④ ページネーションオブジェクトを生成
    pagination = Pagination(
        page=page,
        total=len(entries),
        per_page=per_page,
        css_framework="bootstrap5",
    )

    # ⑤ 切り出した3件（res）と pagination オブジェクトを HTML へ渡す
    return render_template("index.html", rows=res, pagination=pagination)


@app.route("/about")
def about():
    """About ページ (/about) のルーティング"""
    return render_template("about.html")


@app.route("/post")
def post():
    """記事詳細 ページ (/post) のルーティング"""
    return render_template("post.html")


@app.route("/entries/<int:entry_id>")
def show_entry(entry_id):
    """記事詳細ページ (/entries/<entry_id>) のルーティング"""
    # ① 指定された entry_id のレコードを DB（Blogpostモデル）から1件抽出
    entry = db.session.get(models.Blogpost, entry_id)

    # ② 抽出した1件のデータを entry 変数として detail.html へ渡す
    return render_template("detail.html", entry=entry)
