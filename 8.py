from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/login", methods=["POST"])
def login():
  # silent=True prevents a crash if no JSON is sent
  data = request.get_json(silent=True)

  if not isinstance(data, dict):
    return jsonify({"success": False, "message": "Invalid JSON body"}), 400

  username = data.get("username")
  password = data.get("password")

  if not username or not password:
    return (
        jsonify({
            "success": False,
            "message": "Username and password are required",
        }),
        400,
    )

  if username == "admin" and password == "1234":
    return jsonify({"success": True, "message": "Login successful"}), 200

  return (
      jsonify({"success": False, "message": "Invalid username or password"}),
      401,
  )


if __name__ == "__main__":
  app.run(debug=True)
