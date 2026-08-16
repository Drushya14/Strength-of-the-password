from flask import Flask, render_template, request
import re

app = Flask(__name__)

# Common passwords that should not be considered unique
COMMON_PASSWORDS = {
    "password",
    "password123",
    "123456",
    "12345678",
    "123456789",
    "qwerty",
    "qwerty123",
    "admin",
    "welcome",
    "abc123"
}

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        password = request.form.get("password", "")

        length_ok = len(password) >= 8
        uppercase_ok = bool(re.search(r"[A-Z]", password))
        lowercase_ok = bool(re.search(r"[a-z]", password))
        number_ok = bool(re.search(r"[0-9]", password))
        special_ok = bool(re.search(r"[^A-Za-z0-9]", password))

        unique_ok = password.lower() not in COMMON_PASSWORDS

        complexity_score = sum([
            uppercase_ok,
            lowercase_ok,
            number_ok,
            special_ok
        ])

        if not unique_ok:
            strength = "Weak"
            message = "This is a common password. Choose a more unique password."

        elif not length_ok:
            strength = "Weak"
            message = "Password should be at least 8 characters long."

        elif complexity_score < 3:
            strength = "Medium"
            message = "Add more uppercase, lowercase, numbers, or special characters."

        else:
            strength = "Strong"
            message = "Strong password! It has good length, complexity, and uniqueness."

        result = {
            "strength": strength,
            "message": message,
            "length_ok": length_ok,
            "complexity_score": complexity_score,
            "unique_ok": unique_ok
        }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
