
from flask import Blueprint, request, jsonify
from services.student_service import StudentService
from storage.student_store import StudentStore

students_bp = Blueprint("students", __name__)

student_store = StudentStore()
student_service = StudentService(student_store)


@students_bp.route("/students", methods=["GET"])
def get_students():
    """Return all student records."""
    students = student_service.get_all_students()
    return jsonify(students), 200


@students_bp.route("/students", methods=["POST"])
def add_student():
    """Create a new student record."""
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON data is required"}), 400

    name = data.get("name")
    mark = data.get("mark")

    try:
        student = student_service.add_student(name, mark)
        return jsonify({
            "message": "Student added successfully",
            "student": student
        }), 201

    except ValueError as error:
        return jsonify({"error": str(error)}), 400


@students_bp.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    """Update an existing student record."""
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON data is required"}), 400

    existing_student = student_store.find_by_id(student_id)

    if existing_student is None:
        return jsonify({"error": "Student not found"}), 404

    name = data.get("name", existing_student["name"])
    mark = data.get("mark", existing_student["mark"])

    try:
        student = student_service.update_student(
            student_id, name, mark
        )

        return jsonify({
            "message": "Student updated successfully",
            "student": student
        }), 200

    except ValueError as error:
        return jsonify({"error": str(error)}), 400


@students_bp.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    """Delete a student record."""
    deleted = student_service.delete_student(student_id)

    if not deleted:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({
        "message": "Student deleted successfully"
    }), 200
