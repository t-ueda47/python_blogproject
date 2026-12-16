"""
お問い合わせ（contact）モジュールのフォームを定義するモジュール。
"""
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email


class InquiryForm(FlaskForm):
    """お問い合わせフォームクラス"""

    # お名前の入力欄
    username = StringField(
        "お名前",
        validators=[DataRequired(message="お名前の入力は必須です。")],
    )

    # メールアドレスの入力欄（Email() で形式を自動チェック）
    email = StringField(
        "メールアドレス",
        validators=[
            DataRequired(message="メールアドレスの入力は必須です。"),
            Email(message="正しいメールアドレスの形式で入力してください。"),
        ],
    )

    # お問い合わせ内容の入力欄（複数行テキスト）
    message = TextAreaField(
        "お問い合わせ内容",
        validators=[DataRequired(message="お問い合わせ内容の入力は必須です。")],
    )

    # 送信ボタン
    submit = SubmitField("送信する")