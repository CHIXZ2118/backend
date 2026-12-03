import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)


def get_db_connection():
    conn = sqlite3.connect('students.db')
    conn.row_factory = sqlite3.Row
    return conn


@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.get_json(silent=True)

    if not data or not isinstance(data, dict) or not data.get('name'):
        return jsonify({'error': 'Student name is required'}), 400

    new_name = str(data.get('name')).strip()
    if not new_name:
        return jsonify({'error': 'Student name is required'}), 400

    conn = get_db_connection()
    student = conn.execute('SELECT * FROM students WHERE id = ?', (id,)).fetchone()

    if student is None:
        conn.close()
        return jsonify({'error': 'Student not found'}), 404

    conn.execute('UPDATE students SET name = ? WHERE id = ?', (new_name, id))
    conn.commit()
    conn.close()

    return (
        jsonify({
            'message': 'Student name updated successfully',
            'id': id,
            'name': new_name,
        }),
        200,
    )


@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    conn = get_db_connection()
    student = conn.execute('SELECT * FROM students WHERE id = ?', (id,)).fetchone()

    if student is None:
        conn.close()
        return jsonify({'error': 'Student not found'}), 404

    conn.execute('DELETE FROM students WHERE id = ?', (id,))
    conn.commit()
    conn.close()

    return jsonify({'message': 'Student deleted successfully'}), 200


if __name__ == '__main__':
    app.run(debug=True)