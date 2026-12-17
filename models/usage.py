from peewee import Model, CharField, DecimalField
from .db import db

class Usage(Model):
    category = CharField()
    name = CharField()
    payment = CharField()
    price = DecimalField()

    class Meta:
        database = db