from data_store import products_dic, find_product, DEFAULT_MESSAGE, get_product_identity

# FUNCTION + SET: Show unique brand
def show_category():
    if not products_dic:
        print("No category available.")
        return

    # SET: Automatically removes duplicates
    brand = {
        student["brand"]
        for student in products_dic
        if student.get("brand")
    }

    print("\nUnique brand:")

    for brand in sorted(brand):
        print("-", brand)