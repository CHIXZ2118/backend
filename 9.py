from flask import Flask, request, jsonify

app = Flask(__name__)

orders = []


@app.route("/addOrders", methods=["POST"])
def add_order():
    data = request.get_json()
    user = data.get("user")
    product = data.get("product")
    quantity = data.get("quantity")

    if not user or not product or not quantity:
        return jsonify({
            "message": "All fields are required"
        }), 400

    order = {
        "id": len(orders) + 1,
        "user": user,
        "product": product,
        "quantity": quantity
    }
    orders.append(order)

    return jsonify({
        "message": "Order added successfully",
        "order": order
    }), 201


@app.route("/showOrders", methods=["GET"])
def show_orders():
    return jsonify(orders)


if __name__ == "__main__":
    app.run(debug=True)
