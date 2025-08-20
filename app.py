from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# In-memory product store
products = []

def find_product(name):
    return next((product for product in products if product["name"] == name), None)

# Render frontend
@app.route('/')
def home():
    return render_template('index.html')

# API routes
@app.route('/products', methods=['POST'])
def add_product():
    data = request.get_json()
    if not data.get("name") or not isinstance(data.get("name"), str):
        return jsonify({"error": "Product name is required and must be a string"}), 400
    if not isinstance(data.get("price"), (int, float)) or data["price"] <= 0:
        return jsonify({"error": "Price must be a number greater than 0"}), 400
    if not isinstance(data.get("in_stock"), bool):
        return jsonify({"error": "in_stock must be True or False"}), 400
    if find_product(data["name"]):
        return jsonify({"error": "Product already exists"}), 400
    products.append(data)
    return jsonify({"message": "Product added", "product": data}), 201

@app.route('/products', methods=['GET'])
def get_products():
    return jsonify(products), 200

@app.route('/products/<string:name>', methods=['GET'])
def get_product(name):
    product = find_product(name)
    if not product:
        return jsonify({"error": "Product not found"}), 404
    return jsonify(product), 200

@app.route('/products/<string:name>', methods=['PUT'])
def update_product(name):
    product = find_product(name)
    if not product:
        return jsonify({"error": "Product not found"}), 404
    data = request.get_json()
    if "price" in data:
        if not isinstance(data["price"], (int, float)) or data["price"] <= 0:
            return jsonify({"error": "Price must be a number greater than 0"}), 400
        product["price"] = data["price"]
    if "in_stock" in data:
        if not isinstance(data["in_stock"], bool):
            return jsonify({"error": "in_stock must be True or False"}), 400
        product["in_stock"] = data["in_stock"]
    return jsonify({"message": "Product updated", "product": product}), 200

@app.route('/products/<string:name>', methods=['DELETE'])
def delete_product(name):
    product = find_product(name)
    if not product:
        return jsonify({"error": "Product not found"}), 404
    products.remove(product)
    return jsonify({"message": "Product deleted"}), 200

if __name__ == '__main__':
    app.run(debug=False)
