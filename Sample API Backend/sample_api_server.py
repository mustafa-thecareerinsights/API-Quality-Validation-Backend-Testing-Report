
"""
Sample API Server for API Quality Validation & Backend Testing Report
Prepared by: Ruknuddin Asrari
"""
from flask import Flask, jsonify, request

app = Flask(__name__)

users = [{"id": 1, "name": "Aisha Khan", "email": "aisha@example.com", "role": "QA"}]
products = [{"id": 1, "name": "Mouse", "sku": "MS-100", "price": 19.99, "stock": 30}]
orders = []

def error(message, status=400, code="VALIDATION_ERROR"):
    return jsonify({"status": "error", "error_code": code, "message": message}), status

@app.get('/api/users')
def get_users():
    return jsonify({"status": "success", "data": users}), 200

@app.post('/api/products')
def create_product():
    data = request.get_json(silent=True)
    if not data:
        return error("Invalid or missing JSON body", 400)
    for field in ["name", "sku", "price", "stock"]:
        if field not in data or data[field] in [None, ""]:
            return error(f"{field} is required", 400)
    if any(p["sku"] == data["sku"] for p in products):
        return error("Duplicate SKU is not allowed", 409, "DUPLICATE_SKU")
    if data["price"] < 0:
        return error("Price cannot be negative", 400)
    item = {"id": len(products)+1, **data}
    products.append(item)
    return jsonify({"status": "success", "message": "Product created", "data": item}), 201

@app.get('/api/products')
def get_products():
    return jsonify({"status": "success", "data": products}), 200

@app.put('/api/products/<int:product_id>')
def update_product(product_id):
    item = next((p for p in products if p["id"] == product_id), None)
    if not item:
        return error("Product not found", 404, "NOT_FOUND")
    item.update(request.get_json(silent=True) or {})
    return jsonify({"status": "success", "message": "Product updated", "data": item}), 200

@app.delete('/api/products/<int:product_id>')
def delete_product(product_id):
    global products
    if not any(p["id"] == product_id for p in products):
        return error("Product not found", 404, "NOT_FOUND")
    products = [p for p in products if p["id"] != product_id]
    return jsonify({"status": "success", "message": "Product deleted"}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)
