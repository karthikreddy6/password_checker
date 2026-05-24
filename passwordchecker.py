from flask import Flask, render_template, request
import re

app = Flask(__name__)

def check_password_strength(password):

    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Include numbers")

    if re.search(r"[!@#$%^&*]", password):
        score += 1
    else:
        suggestions.append("Use special characters")

    if score <= 2:
        strength = "Weak"
        color = "red"

    elif score <= 4:
        strength = "Medium"
        color = "orange"

    else:
        strength = "Strong"
        color = "lime"

    return strength, color, suggestions


@app.route("/", methods=["GET", "POST"])
def home():

    strength = ""
    color = ""
    suggestions = []

    if request.method == "POST":

        password = request.form.get("password")

        if password:
            strength, color, suggestions = check_password_strength(password)

    return render_template(
        "index.html",
        strength=strength,
        color=color,
        suggestions=suggestions
    )


if __name__ == "__main__":
    app.run(debug=True)