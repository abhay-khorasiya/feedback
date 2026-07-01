from flask_wtf import FlaskForm
from wtforms import Field, StringField, passwordField, SubmitField
from wtforms.validators import DataRequired, Email, Length, email


class ragistrationForm(FlaskForm):
    name = StringField("Full name" , validators=[DataRequired()])
    email = StringField("Email" , validators=[DataRequired(),Email()])
    password = passwordField("password" , validators=[DataRequired(),Length(min=6)])
    submit = SubmitField("Register")

