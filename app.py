
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Temporary student record storage
students = []
next_id = 1


# Homepage route
@app.route("/")
def home():
    return render_template("index.html")


# Get all students
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students), 200


# Add a new student
@app.route("/students", methods=["POST"])
def add_student():
    global next_id

    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "JSON data is required"}), 400

    name = data.get("name")
    mark = data.get("mark")

    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "Valid name is required"}), 400

    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        return jsonify({"error": "Mark must be a number"}), 400

    if mark < 0 or mark > 100:
        return jsonify({"error": "Mark must be between 0 and 100"}), 400

    student = {
        "id": next_id,
        "name": name.strip(),
        "mark": mark
    }

    students.append(student)
    next_id += 1

    return jsonify({
        "message": "Student added successfully",
        "student": student
    }), 201


# Update an existing student
@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "JSON data is required"}), 400

    for student in students:
        if student["id"] == student_id:

            name = data.get("name", student["name"])
            mark = data.get("mark", student["mark"])

            if not isinstance(name, str) or not name.strip():
                return jsonify({"error": "Valid name is required"}), 400

            if isinstance(mark, bool) or not isinstance(mark, (int, float)):
                return jsonify({"error": "Mark must be a number"}), 400

            if mark < 0 or mark > 100:
                return jsonify({"error": "Mark must be between 0 and 100"}), 400

            student["name"] = name.strip()
            student["mark"] = mark

            return jsonify({
                "message": "Student updated successfully",
                "student": student
            }), 200

    return jsonify({"error": "Student not found"}), 404


# Delete a student
@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)

            return jsonify({
                "message": "Student deleted successfully"
            }), 200

    return jsonify({"error": "Student not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
