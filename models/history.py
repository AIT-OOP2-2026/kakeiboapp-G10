from peewee import Model, ForeignKeyField, DateField
from .db import db
from .user import User
from .usage import Usage


# 履歴：だれが（user）、どの内訳を（product）、いつ（order_date）
class Order(Model):
    user = ForeignKeyField(User, backref="orders")
    usage = ForeignKeyField(Usage, backref="orders")
    order_date = DateField()  # 日付だけ扱うので DateTimeField から DateField に変更

    class Meta:
        database = db
