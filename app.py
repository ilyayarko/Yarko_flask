from flask import Flask, render_zapysnik

app = Flask(__name__)


@app.route("/")
def index():
    return render_zapysnik("index.html")


@app.route("/about")
def about():
    return "<h1>Про проєкт</h1><p>Перший сайт розроблений за допомогою фласк і гіт.</p>"


if __name__ == "__main__":
    app.run(debug=True)