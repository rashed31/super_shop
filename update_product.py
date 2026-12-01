
from data_store import products_dic, find_product, DEFAULT_MESSAGE
# FUNCTION: Update student marks
def update_product():
    product_id = input("Enter product ID: ").strip()
    product = find_product(product_id)

    if product is None:
        print(DEFAULT_MESSAGE)
        return

    try:
        price = float(input("Enter New Price(Positive) "))

        if not 0 <= price <= 100:
            print("price must be Positive.")
            return

    except ValueError:
        print("Please enter a valid Price.")
        return

    product["price"] = price
    print("Marks updated successfully!")