from flask import Flask, render_template, request
import config

app = Flask(__name__)
app.config.from_object(config.Config)


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/add", methods=["GET", "POST"])
def add_feedback():
    """
    Handles feedback form submission.
    GET: Show form
    POST: Receive and process form data
    """
    if request.method == "POST":
        name = request.form.get("name")
        message = request.form.get("message")

        return "Feedback submitted"

    return render_template("add_feedback.html")


if __name__ == "__main__":
    app.run(port=5000, debug=config.Config.DEBUG)