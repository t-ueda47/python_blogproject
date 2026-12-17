"""
お問い合わせ（contact）モジュールのビュー関数（ルーティング処理）を定義するモジュール。
"""

from flask import (
    Blueprint,
    current_app,
    flash,
    redirect,
    render_template,
    url_for,
)
from flask_mailman import EmailMessage

from apps.contact import forms

# 識別名を contact にして Blueprint オブジェクトを生成
contact = Blueprint(
    "contact",
    __name__,
    template_folder="templates",
)


@contact.route("/contact", methods=["GET", "POST"])
def index():
    """お問い合わせページの表示およびGmail送信処理を行うビュー関数"""
    form = forms.InquiryForm()

    if form.validate_on_submit():
        # メールデータの組み立て（管理者＝自分のGmail宛てに送信）
        msg = EmailMessage(
            subject=f"【ブログお問い合わせ】{form.username.data}様より",
            body=(
                f"お名前: {form.username.data}\n"
                f"メールアドレス: {form.email.data}\n\n"
                f"【お問い合わせ内容】\n{form.message.data}"
            ),
            to=[current_app.config["MAIL_USERNAME"]],
            reply_to=[form.email.data],
        )
        # メール送信を実行
        msg.send()

        # 完了メッセージをセットしてリダイレクト（二重送信防止）
        flash("お問い合わせを送信しました。ありがとうございます！", "success")
        return redirect(url_for("contact.index"))

    return render_template("contact.html", form=form)
