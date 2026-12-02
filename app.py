
from flask import Flask, render_template
from routes.students import students_bp

app = Flask(__name__)

# Register student API routes
app.register_blueprint(students_bp)


@app.route("/")
def home():
    """Display the student management homepage."""
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
