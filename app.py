from flask import Flask,render_template

app = Flask(__name__)
import sqlite3

@app.route('/')
def index():
    return render_template("index.html")
@app.route('/index')
def home():
    # return render_template("index.html")  or
    return index()
@app.route('/movie')
def movie():
    return render_template("movie.html")
@app.route('/word')
def word():
    return render_template("word.html")
@app.route('/score')
def score():
    return render_template("score.html")
@app.route('/future')
def future():
    return render_template("future.html")


if __name__ == '__main__':
    app.run()
