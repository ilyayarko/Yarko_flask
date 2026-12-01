from flask import Flask, render_template, request, redirect, url_for, g, session

app = Flask(__name__, template_folder="zapysnik")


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