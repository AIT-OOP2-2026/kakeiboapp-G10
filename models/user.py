from peewee import Model, CharField, IntegerField
from .db import db

class User(Model):
    name = CharField()
    position = IntegerField()

    class Meta:
        database = db