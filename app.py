from flask import Flask, render_template, request
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField

app = Flask(__name__)
app.config['SECRET_KEY'] = 'mysecret'

todos = ["Learn Flask", "Build a cool app", "Setup venv "]

#creating form with wtforms
class TodoForm(FlaskForm):
    todo = StringField("Todo")
    submit = SubmitField("Add Todo")

""" define one of our routes which means that where the user can go in our app and what they can do there, operatonal like get or post"""
@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template('index.html', todos=todos, template_form=TodoForm()) #new instance of the form class