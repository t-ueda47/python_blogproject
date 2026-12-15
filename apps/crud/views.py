"""
CRUDモジュールのビュー関数（ルーティング処理）を定義するモジュール。
"""

from flask import (
    Blueprint,
    current_app,
    redirect,
    render_template,
    session,
    url_for,
)
from sqlalchemy import select
from apps.crud import forms
from apps import models

# 識別名を crud にして Blueprint オブジェクトを生成
crud = Blueprint(
    "crud",
    __name__,
    template_folder="templates",
    static_folder="static_crud",
)


# 記事投稿ページのルーティングとビュー関数
@crud.route("/create", methods=["GET", "POST"])
def article():
    """記事投稿ページの表示およびフォーム送信（DB登録）を処理するビュー関数。"""

    # 【循環参照対策】app.py とのお互い違いの読み込みエラーを防ぐため、関数内でインポート
    from apps.app import db

    # フォームインスタンスの生成
    form_art = forms.ArticlePost()

    # 送信ボタンが押され、バリデーション（入力チェック）が成功した場合
    if form_art.validate_on_submit():
        blogpost = models.Blogpost(
            title=form_art.post_title.data,
            contents=form_art.post_contents.data,
        )
        db.session.add(blogpost)
        db.session.commit()

        return redirect(url_for("crud.article"))

    # 画面アクセス時（GET）またはバリデーションエラー時
    return render_template("create.html", form=form_art)


# ① 削除ページのログインルーティング (/admindelete)
@crud.route("/admindelete", methods=["GET", "POST"])
def login_del():
    """削除ページのログイン画面の表示およびフォーム送信（認証）"""

    form = forms.AdminForm()
    session["logged_in"] = False

    if form.validate_on_submit():
        # current_app を使用して settings.py の設定値を安全に参照
        if (
            form.username.data != current_app.config["ADMIN_USERNAME"]
            or form.password.data != current_app.config["ADMIN_PASSWORD"]
        ):
            form.username.errors.append("ユーザー名またはパスワードが違います。")
            return render_template("login_delete.html", form=form)
        else:
            session["logged_in"] = True
            return redirect(url_for("crud.delete_entry"))

    return render_template("login_delete.html", form=form)


# ② 削除対象の記事一覧表示ルーティング (/delete)
@crud.route("/delete", methods=["GET", "POST"])
def delete_entry():
    """削除対象の記事一覧表示ページの表示および削除処理を行うビュー関数。"""
    # ログイン状態のチェック
    if not session.get("logged_in"):
        return redirect(url_for("crud.login_del"))

    # 循環参照対策の遅延インポート
    from apps.app import db

    stmt = select(models.Blogpost).order_by(models.Blogpost.id.desc())
    entries = db.session.execute(stmt).scalars().all()
    return render_template("delete.html", entries=entries)


# ③ 実際の記事削除処理ルーティング (/delete/<int:entry_id>)
@crud.route("/delete/<int:entry_id>")
def delete(entry_id):
    """記事削除処理を行うビュー関数。"""

    # 循環参照対策の遅延インポート
    from apps.app import db

    entry = db.session.get(models.Blogpost, entry_id)
    db.session.delete(entry)
    db.session.commit()

    # ログアウト処理を行ってログイン画面へ戻る
    session.pop("logged_in", None)
    return redirect(url_for("crud.login_del"))
