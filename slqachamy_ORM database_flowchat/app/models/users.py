from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import true

db = SQLAlchemy()
db.create_all() # create all table based on the models
# class become table  & varriable become column
class User(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(200), unique=False)
    posts = db.relationship('Post',backref='author',lazy=True)

