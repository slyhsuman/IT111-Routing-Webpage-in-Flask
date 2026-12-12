# Flask is a third-party library, so it has to be imported before I can use its tools.
# Flask is the class that builds the web app, and render_template loads HTML files.
from flask import Flask, render_template

# This creates the Flask application object. It is the center of the app and keeps track of my routes.
# __name__ tells Flask where this file is, so it can find the templates folder.
app = Flask(__name__)

# @app.route() is a decorator that connects a URL path to the Python function below it.
# When a browser asks for "/", Flask runs home().
@app.route("/")
def home():
    # render_template() loads a separate HTML file from the templates folder,
    # which keeps my Python and HTML organized instead of putting HTML inside Python strings.
    return render_template("home.html")

# The browser requests /about, Flask matches the route, runs about(), and sends back the HTML as the response.
@app.route("/about")
def about():
    return render_template("about.html")

# This route connects the /contact address to the contact() function.
@app.route("/contact")
def contact():
    return render_template("contact.html")

# This starts the local development server only when I run this file directly.
if __name__ == "__main__":
    app.run(debug=True)