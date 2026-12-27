from flask import Flask, render_template

# static_folder="public" serve a foto em /salao.jpg quando corre localmente
app = Flask(__name__, static_folder="public", static_url_path="")


@app.route("/")
def home():
    return render_template("primeiro.html")


if __name__ == "__main__":
    app.run(debug=True)