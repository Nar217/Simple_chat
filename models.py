from peewee import *

db_users = SqliteDatabase('Users.db')

class BaseModel(Model):
    class Meta:
        database = db_users

class User(BaseModel):
    username = CharField()
    name = CharField()
    surname = CharField()
    email = CharField()
    password = CharField()
    is_veryfied = BooleanField()

class Chat(BaseModel):
    user1 = ForeignKeyField(User)
    user2 = ForeignKeyField(User)

class Message(BaseModel):
    text = CharField()
    date = DateTimeField()
    user = ForeignKeyField(User)
    chat = ForeignKeyField(Chat)
class chat_users(BaseModel):
    user = ForeignKeyField(User)
    chat = ForeignKeyField(Chat)

db_users.connect()

db_users.create_tables([User,Chat,Message,chat_users])


