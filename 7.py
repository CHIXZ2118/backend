from flask import Flask, request, jsonify

app = Flask(__name__)

tasks = []


@app.route("/tasks", methods=["POST"])
def add_task():
  # silent=True prevents a 400 Bad Request crash if the user forgets to send JSON
  data = request.get_json(silent=True)

  if not data or not isinstance(data, dict):
    return jsonify({"message": "Invalid or missing JSON body"}), 400

  title = data.get("title")
  status = data.get("status", "pending")

  # Ensure title is a non-empty string
  if not title or not str(title).strip():
    return jsonify({"message": "Task title is required"}), 400

  task = {
      "id": len(tasks) + 1,
      "title": str(title).strip(),
      "status": status,
  }
  tasks.append(task)

  return jsonify({"message": "Task added", "task": task}), 201


@app.route("/tasks", methods=["GET"])
def get_tasks():
  return jsonify(tasks), 200


if __name__ == "__main__":
  app.run(debug=True)
