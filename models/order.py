from peewee import Model, ForeignKeyField, DateTimeField
from .db import db
from .user import User
from .usage import Usage

class Order(Model):
    user = ForeignKeyField(User, backref='orders')
    usage = ForeignKeyField(Usage, backref='orders')
    order_date = DateTimeField()

    class Meta:
        database = db
