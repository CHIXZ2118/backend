import re
from flask import Flask, jsonify, request

app = Flask(__name__)


def is_valid_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None


@app.route('/register', methods=['POST'])
def register():
    data = request.get_json(silent=True)

    if not data or not isinstance(data, dict):
        return jsonify({'success': False, 'message': 'No data provided'}), 400

    name = data.get('name')
    email = data.get('email')

    if not name or not isinstance(name, str) or not name.strip():
        return jsonify({'success': False, 'message': 'Name is required'}), 400

    if not email or not isinstance(email, str) or not email.strip():
        return jsonify({'success': False, 'message': 'Email is required'}), 400

    clean_name = name.strip()
    clean_email = email.strip()

    if not is_valid_email(clean_email):
        return (
            jsonify({'success': False, 'message': 'Invalid email format'}),
            400,
        )

    return (
        jsonify({
            'success': True,
            'message': 'Student registered successfully',
            'student': {'name': clean_name, 'email': clean_email},
        }),
        201,
    )


if __name__ == '__main__':
    app.run(debug=True)
