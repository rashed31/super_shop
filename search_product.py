from data_store import products_dic, find_product, DEFAULT_MESSAGE, get_product_identity

# FUNCTION: Search product
def search_product():
    product_id = input("Enter product ID to search: ").strip()
    product = find_product(product_id)

    if product is None:
        print(DEFAULT_MESSAGE)
        return

    identity = get_product_identity(product)

    print("\n--- product Found ---")
    print("ID:", identity[0])
    print("Name:", identity[1])
    print("Age:", product.get("age", DEFAULT_MESSAGE))
    print("Department:",
          product.get("department", DEFAULT_MESSAGE))
    print("Marks:", product.get("marks", DEFAULT_MESSAGE))