import os

# モジュールの親ディレクトリのフルパスを取得
basedir = os.path.dirname(os.path.dirname(__file__))

# データベース（blog.sqlite）の保存場所を指定
SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'blog.sqlite')

# .env からシークレットキーを読み込む
SECRET_KEY = os.environ.get('SECRET_KEY')

# 管理者のユーザー名とパスワード
USERNAME = 'admin'
PASSWORD = 'abcd1234'
