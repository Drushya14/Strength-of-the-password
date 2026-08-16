from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        password = request.form.get("password", "")

        result = {
            "message": "Password received successfully!"
        }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)