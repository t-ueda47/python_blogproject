"""タグの自動生成（html側では{{変数名}}）と、バリデーション"""

from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired


class ArticlePost(FlaskForm):
    """投稿ページのフォームクラス"""

    # 1. 記事タイトルの入力欄 (1行テキスト)
    post_title = StringField(
        "タイトル", validators=[DataRequired(message="入力が必要です。")]
    )

    # 2. 記事本文の入力欄 (複数行テキスト)
    post_contents = TextAreaField(
        "本文", validators=[DataRequired(message="入力が必要です。")]
    )

    # 3. 送信ボタン
    submit = SubmitField("投稿する")


# 管理者ログイン用のフォームクラス
class AdminForm(FlaskForm):
    """管理者ログイン用のフォームクラス"""

    # 管理者名の入力欄 (1行テキスト)
    username = StringField(
        "管理者名", validators=[DataRequired(message="入力が必要です。")]
    )

    # パスワードの入力欄 (1行テキスト)
    password = StringField(
        "パスワード", validators=[DataRequired(message="入力が必要です。")]
    )

    # 送信ボタン
    submit = SubmitField("ログイン")
