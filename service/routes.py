# Task 4a: READ
@app.route("/products/<int:product_id>", methods=["GET"])
def get_products(product_id):
    """Retrieves a single Product"""
    app.logger.info("Request for product with id: %s", product_id)
    product = Product.find(product_id)
    if not product:
        abort(status.HTTP_404_NOT_FOUND, f"Product with id '{product_id}' was not found.")
    return make_response(jsonify(product.serialize()), status.HTTP_200_OK)

# Task 4b: UPDATE
@app.route("/products/<int:product_id>", methods=["PUT"])
def update_products(product_id):
    """Updates an existing Product"""
    app.logger.info("Request to update product with id: %s", product_id)
    product = Product.find(product_id)
    if not product:
        abort(status.HTTP_404_NOT_FOUND, f"Product with id '{product_id}' was not found.")
    product.deserialize(request.get_json())
    product.id = product_id
    product.update()
    return make_response(jsonify(product.serialize()), status.HTTP_200_OK)

# Task 4c: DELETE
@app.route("/products/<int:product_id>", methods=["DELETE"])
def delete_products(product_id):
    """Deletes a Product"""
    app.logger.info("Request to delete product with id: %s", product_id)
    product = Product.find(product_id)
    if product:
        product.delete()
    return make_response("", status.HTTP_204_NO_CONTENT)

# Task 4d: LIST ALL / LIST BY NAME / CATEGORY / AVAILABILITY
@app.route("/products", methods=["GET"])
def list_products():
    """Returns all of the Products"""
    app.logger.info("Request for product list")
    products = []
    category = request.args.get("category")
    name = request.args.get("name")
    available = request.args.get("available")

    if category:
        products = Product.find_by_category(category)
    elif name:
        products = Product.find_by_name(name)
    elif available:
        products = Product.find_by_availability(available.lower() in ["true", "yes", "1"])
    else:
        products = Product.all()

    results = [product.serialize() for product in products]
    return make_response(jsonify(results), status.HTTP_200_OK)