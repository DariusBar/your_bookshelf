from flask import Flask, render_template
from flask_scss import Scss
from flask_sqlalchemy import SQLAlchemy

# My app
app = Flask(__name__)

# the home page
@app.route("/")
def index():
    user = {'username': 'Barbara'}
    return render_template("index.html", title='Home', user=user)

if __name__ in "__main__":
    app.run(debug=True)
