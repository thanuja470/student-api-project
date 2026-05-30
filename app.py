from flask import Flask, request, jsonify

app = Flask(__name__)

# Temporary database (List)
students = [
    {"id": 1, "name": "Thanuja", "age": 21},
    {"id": 2, "name": "Ravi", "age": 22}
]
@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)
@app.route('/students', methods=['POST'])
def add_student():
    data = request.json
    
    new_student = {
        "id": len(students) + 1,
        "name": data["name"],
        "age": data["age"]
    }
    
    students.append(new_student)
    return jsonify({"message": "Student added", "data": new_student}), 201
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.json
    
    for student in students:
        if student["id"] == id:
            student["name"] = data.get("name", student["name"])
            student["age"] = data.get("age", student["age"])
            
            return jsonify({"message": "Student updated", "data": student})
    
    return jsonify({"message": "Student not found"}), 404
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    global students
    
    students = [s for s in students if s["id"] != id]
    
    return jsonify({"message": "Student deleted"})
if __name__ == '__main__':
    app.run(debug=True)