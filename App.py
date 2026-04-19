from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/email", methods=["GET", "POST"])
def email():
    if request.method == "POST":
        email = request.form["email"]

        if "@" in email and "." in email:
            msg = "Email to‘g‘ri"
        else:
            msg = "Email noto‘g‘ri"

        return render_template("result49.html", msg=msg)

    return render_template("index49.html")

if __name__ == "__main__":
    app.run(debug=True)
