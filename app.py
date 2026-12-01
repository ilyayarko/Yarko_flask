from flask import Flask, render_template

app = Flask(__name__, template_folder="zapysnik")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/about")
def about():
    return "<h1>Про проєкт</h1><p>Перший сайт розроблений за допомогою фласк і гіт.</p>"


if __name__ == "__main__":
    app.run(debug=True)