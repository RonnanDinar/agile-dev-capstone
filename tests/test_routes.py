# Task 3a: READ
def test_get_product(self):
    """It should Get a single Product"""
    test_product = self._create_products(1)[0]
    response = self.client.get(f"{BASE_URL}/{test_product.id}")
    self.assertEqual(response.status_code, status.HTTP_200_OK)
    data = response.get_json()
    self.assertEqual(data["name"], test_product.name)

# Task 3b: UPDATE
def test_update_product(self):
    """It should Update an existing Product"""
    test_product = self._create_products(1)[0]
    response = self.client.post(BASE_URL, json=test_product.serialize())
    self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    new_product = response.get_json()
    new_product["category"] = "UNKNOWN"
    response = self.client.put(f"{BASE_URL}/{new_product['id']}", json=new_product)
    self.assertEqual(response.status_code, status.HTTP_200_OK)
    updated_product = response.get_json()
    self.assertEqual(updated_product["category"], "UNKNOWN")

# Task 3c: DELETE
def test_delete_product(self):
    """It should Delete a Product"""
    test_product = self._create_products(1)[0]
    response = self.client.post(BASE_URL, json=test_product.serialize())
    self.assertEqual(response.status_code, status.HTTP_201_CREATED)
    product_id = response.get_json()["id"]

    response = self.client.delete(f"{BASE_URL}/{product_id}")
    self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

# Task 3d-3g: LIST ALL / FIND BY (Query Parameters)
def test_get_product_list(self):
    """It should Get a list of Products"""
    self._create_products(5)
    response = self.client.get(BASE_URL)
    self.assertEqual(response.status_code, status.HTTP_200_OK)
    data = response.get_json()
    self.assertEqual(len(data), 5)