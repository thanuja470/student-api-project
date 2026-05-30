from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)   # ✅ YOU MISSED THIS

# DB Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="thanuja",
    database="student_db"
)

cursor = db.cursor(dictionary=True)

# GET students
@app.route('/students', methods=['GET'])
def get_students():
    cursor.execute("SELECT * FROM students")
    result = cursor.fetchall()
    return jsonify(result)
@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    query = "SELECT * FROM students WHERE id=%s"
    cursor.execute(query, (id,))
    student = cursor.fetchone()

    if student:
        return jsonify(student)

    return {"message": "Student not found"}, 404
# POST student
@app.route('/students', methods=['POST'])
def add_student():
    data = request.json

    if not data:
        return {"error": "JSON required"}, 400

    if "id" not in data or "name" not in data or "age" not in data:
        return {"error": "id, name and age required"}, 400

    query = "INSERT INTO students (id, name, age) VALUES (%s, %s, %s)"
    values = (data["id"], data["name"], data["age"])

    try:
        cursor.execute(query, values)
        db.commit()
        return {"message": "Student added"}, 201

    except Exception as e:
        return {"error": str(e)}, 500




# PUT student
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.json
    
    query = "UPDATE students SET name=%s, age=%s WHERE id=%s"
    values = (data["name"], data["age"], id)
    
    cursor.execute(query, values)
    db.commit()
    
    return jsonify({"message": "Student updated"})

# DELETE student
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    query = "DELETE FROM students WHERE id=%s"
    
    cursor.execute(query, (id,))
    db.commit()
    
    return jsonify({"message": "Student deleted"})


if __name__ == '__main__':
    app.run(debug=True)