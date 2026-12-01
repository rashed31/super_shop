from data_store import products_dic, find_product, DEFAULT_MESSAGE, get_product_identity

# FUNCTION: Delete product
def delete_product():
    product_id = input("Enter product ID to delete: ").strip()
    product = find_product(product_id)

    if product is None:
        print(DEFAULT_MESSAGE)
        return

    products_dic.remove(product)
    print("product deleted successfully!")