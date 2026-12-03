from flask import Flask, jsonify, request

app = Flask(__name__)

orders = []


@app.route("/addOrders", methods=["POST"])
def add_order():
  # silent=True prevents a crash if the request has no JSON body
  data = request.get_json(silent=True)

  if not isinstance(data, dict):
    return jsonify({"message": "Invalid or missing JSON body"}), 400

  user = data.get("user")
  product = data.get("product")
  quantity = data.get("quantity")

  if not user or not product or quantity is None:
    return jsonify({"message": "All fields are required"}), 400

  # Ensure quantity is a valid positive integer
  if (
      not isinstance(quantity, int)
      or isinstance(quantity, bool)
      or quantity <= 0
  ):
    return jsonify({"message": "Quantity must be a positive integer"}), 400

  order = {
      "id": len(orders) + 1,
      "user": str(user).strip(),
      "product": str(product).strip(),
      "quantity": quantity,
  }
  orders.append(order)

  return jsonify({"message": "Order added successfully", "order": order}), 201


@app.route("/showOrders", methods=["GET"])
def show_orders():
  return jsonify(orders), 200


if __name__ == "__main__":
  app.run(debug=True)
