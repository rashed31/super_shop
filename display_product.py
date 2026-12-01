from data_store import products_dic, find_product, DEFAULT_MESSAGE, get_product_identity

# FUNCTION: Display all products
def display_product():
    if not products_dic:
        print("No product records available.")
        return

    print("\n========== product LIST ==========")

    for product in products_dic:
        identity = get_product_identity(product)

        print(
            f"ID: {identity[0]} | "
            f"Name: {identity[1]} | "
            f"brand: "
            f"{product.get('brand', DEFAULT_MESSAGE)} | "
            f"price: {product.get('price', DEFAULT_MESSAGE)}"
        )