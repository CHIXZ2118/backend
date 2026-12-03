import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)


def get_db_connection():
    conn = sqlite3.connect('students.db')
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            course TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()


@app.route('/students', methods=['POST'])
def add_student():
    data = request.get_json(silent=True)

    if not data or not isinstance(data, dict):
        return jsonify({'message': 'No data provided'}), 400

    name = data.get('name')
    email = data.get('email')
    course = data.get('course')

    if not all([name, email, course]):
        return (
            jsonify({'message': 'Name, email, and course are required'}),
            400,
        )

    conn = get_db_connection()
    cursor = conn.execute(
        'INSERT INTO students (name, email, course) VALUES (?, ?, ?)',
        (name, email, course),
    )
    new_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return jsonify({'message': 'Student added successfully', 'id': new_id}), 201


@app.route('/students', methods=['GET'])
def get_students():
    conn = get_db_connection()
    students = conn.execute('SELECT * FROM students').fetchall()
    conn.close()

    result = [
        {
            'id': student['id'],
            'name': student['name'],
            'email': student['email'],
            'course': student['course'],
        }
        for student in students
    ]
    return jsonify(result), 200


@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    conn = get_db_connection()
    student = conn.execute('SELECT * FROM students WHERE id = ?', (id,)).fetchone()
    conn.close()

    if student is None:
        return jsonify({'message': 'Student not found'}), 404

    return (
        jsonify({
            'id': student['id'],
            'name': student['name'],
            'email': student['email'],
            'course': student['course'],
        }),
        200,
    )


if __name__ == '__main__':
    create_table()
    app.run(debug=True)
