from flask import Flask, jsonify, request

app = Flask(__name__)
@app.route("/")
def home():
    return "Student API Running Successfully"

students = [
    {"id": 1, "name": "Naresh"},
    {"id": 2, "name": "Vignesh"}
]

# GET
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)

# POST
@app.route("/students", methods=["POST"])
def add_student():
    data = request.json
    students.append(data)
    return jsonify({
        "message": "Student Added",
        "student": data
    })

# PUT
@app.route("/students/<int:id>", methods=["PUT"])
def update_student(id):
    data = request.json

    for student in students:
        if student["id"] == id:
            student["name"] = data["name"]

            return jsonify({
                "message": "Student Updated",
                "student": student
            })

    return jsonify({"message": "Student Not Found"})

# DELETE
@app.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):

    for student in students:
        if student["id"] == id:
            students.remove(student)

            return jsonify({
                "message": "Student Deleted"
            })

    return jsonify({"message": "Student Not Found"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)