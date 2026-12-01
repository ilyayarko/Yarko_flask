from flask import Flask, render_template, request, redirect, url_for, g, session
import sqlite3
import click

app = Flask(__name__, template_folder="zapysnik")

DATABASE = 'database.db'

def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(error):
    db = g.pop('db', None)
    if db is not None:
        db.close()

def init_db():
    db = get_db()
    with open('schema.sql', encoding='utf-8') as f:
        db.executescript(f.read())

@click.command('init-db')
def init_db_command():
    init_db()
    click.echo('Initialized the database.')

app.cli.add_command(init_db_command)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/about")
def about():
    return "<h1>Про проєкт</h1><p>Перший сайт розроблений за допомогою фласк і гіт.</p>"

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        return redirect(url_for('index'))
    return render_template('login.html')


if __name__ == "__main__":
    app.run(debug=True)