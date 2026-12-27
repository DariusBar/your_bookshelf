from flask import Flask, render_template
from flask_scss import Scss
from flask_sqlalchemy import SQLAlchemy
from config import Config
from forms import LoginForm

# My app
app = Flask(__name__)
app.config.from_object(Config)

# the home page
@app.route("/")
def index():
    user = {'username': 'Barbara'}
    return render_template("index.html", title='Home', user=user)

# the login page
@app.route("/login", methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        # a way to display messages for the user
        flash('Login requested for user {}, remember_me={}'.format(form.username.data, form.remember_me.data))
        return redirect('/index')
    return render_template('login.html', title='Sign In', form=form)

if __name__ in "__main__":
    app.run(debug=True)
