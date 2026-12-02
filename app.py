
from flask import Flask, render_template
from routes.students import students_bp
from routes.processing import processing_bp

app = Flask(__name__)

app.register_blueprint(students_bp)
app.register_blueprint(processing_bp)


@app.route("/")
def home():
    """Display the student management homepage."""
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
