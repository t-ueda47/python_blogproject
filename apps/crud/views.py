"""
CRUDモジュールのビュー関数（ルーティング処理）を定義するモジュール。
"""

from flask import Blueprint, render_template, url_for, redirect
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
@crud.route('/create', methods=['GET', 'POST'])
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
            contents=form_art.post_contents.data
        )
        db.session.add(blogpost)
        db.session.commit()

        return redirect(url_for('crud.article'))

    # 画面アクセス時（GET）またはバリデーションエラー時
    return render_template('create.html', form=form_art)

