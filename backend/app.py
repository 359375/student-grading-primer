from flask import Flask, jsonify, request
from flask_cors import CORS

import db

app = Flask(__name__)
CORS(app)

# Instructions:
# - Use the functions in backend/db.py in your implementation.
# - You are free to use additional data structures in your solution
# - You must define and tell your tutor one edge case you have devised and how you have addressed this

def _not_found(message):
    return jsonify({"error": message}), 404


def _parse_mark(value, default=None):
    if value is None or value == "":
        return default, True
    if isinstance(value, bool):
        return None, False
    try:
        return int(value), True
    except (TypeError, ValueError):
        return None, False


@app.route("/students")
def get_students():
    """
    Route to fetch all students from the database
    return: Array of student objects
    """
    students = db.get_all_students()
    return jsonify(students), 200

    # TODO: replace with your implementation. This is a mock response
    return jsonify([
        {'course': 'COMP1531', 'id': 1, 'mark': 85, 'name': 'Alice Zhang'},
        {'course': 'COMP1531', 'id': 2, 'mark': 72, 'name': 'Bob Smith'}
    ]), 200


@app.route("/students", methods=["POST"])
def create_student():
    """
    Route to create a new student
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The created student if successful
    """

    # Getting the request body - replace with your implementation
    student_data = request.get_json(silent=True)
    if not isinstance(student_data, dict):
        return _not_found("Invalid request body")

    name = student_data.get("name")
    course = student_data.get("course")
    if not isinstance(name, str) or not name.strip():
        return _not_found("Student name is required")
    if not isinstance(course, str) or not course.strip():
        return _not_found("Student course is required")

    mark, mark_valid = _parse_mark(student_data.get("mark", 0), default=0)
    if not mark_valid:
        return _not_found("Student mark must be a number")

    created = db.insert_student(name.strip(), course.strip(), mark)
    return jsonify(created), 200

    student_data = request.json

    pass


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    """
    Route to update student details by id
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The updated student if successful
    """
    student_data = request.get_json(silent=True)
    if not isinstance(student_data, dict):
        return _not_found("Invalid request body")

    name = student_data.get("name")
    course = student_data.get("course")
    mark = None
    if "mark" in student_data:
        mark, mark_valid = _parse_mark(student_data.get("mark"), default=None)
        if not mark_valid:
            return _not_found("Student mark must be a number")

    if isinstance(name, str):
        name = name.strip()
    if isinstance(course, str):
        course = course.strip()

    updated = db.update_student(student_id, name=name, course=course, mark=mark)
    if updated is None:
        return _not_found("Student not found")
    return jsonify(updated), 200

    pass  # replace with your implementation


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    """
    Route to delete student by id
    return: The deleted student
    """
    deleted = db.delete_student(student_id)
    if deleted is None:
        return _not_found("Student not found")
    return jsonify(deleted), 200

    pass  # replace with your implementation


@app.route("/stats")
def get_stats():
    """
    Route to show the stats of all student marks 
    return: An object with the stats (count, average, min, max)
    """
    students = db.get_all_students()
    marks = [s["mark"] for s in students if isinstance(s.get("mark"), int)]
    if not marks:
        return jsonify({"count": 0, "average": 0, "min": None, "max": None}), 200

    stats = {
        "count": len(marks),
        "average": round(sum(marks) / len(marks), 2),
        "min": min(marks),
        "max": max(marks),
    }
    return jsonify(stats), 200

    pass  # replace with your implementation


@app.route("/")
def health():
    """Health check."""
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
