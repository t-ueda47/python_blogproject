"""Blueプリントの定義"""

from flask import Blueprint

# 識別名を crud にして Blueprint オブジェクトを生成
crud = Blueprint(
    "crud",
    __name__,
    template_folder="templates",
    static_folder="static_crud",
)
