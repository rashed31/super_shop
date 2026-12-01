from data_store import products_dic, find_product, DEFAULT_MESSAGE, get_product_identity

# FUNCTION: Generate report
def generate_report():
    if not products_dic:
        print("No records available for the report.")
        return

    total_price = sum(
        product.get("price", 0)
        for product in products_dic
    )

    average_price = total_price / len(products_dic)

    # SET: Count unique brand
    brand = {
        product["brand"]
        for product in products_dic
        if product.get("brand")
    }

    print("\n========== product REPORT ==========")
    print("Total product:", len(products_dic))
    print("Total category:", len(brand))
    print(f"Average price: {average_price:.2f}")

    top_product = max(
        products_dic,
        key=lambda product: product.get("price", 0)
    )

    print("Top product:", top_product["name"])
    print("Top price:", top_product["price"])