from data_store import find_product, products_dic

# FUNCTION: Add a new student
def add_product():
    print("\n--- Add New Product ---")

    product_id = input("Enter product ID: ").strip()

    if not product_id:
        print("Product ID cannot be empty.")
        return

    if find_product(product_id) is not None:
        print("This Product ID already exists!")
        return

    name = input("Enter Product Name: ").strip()
    brand = input("Enter Brand Name: ").strip()
    model = input("Enter product model: ").strip()

    try:
        
        price = float(input("Enter Price (positive): "))

        if price <= 0 :
            print("Invalid price.")
            return
        

    except ValueError:
        print("Please enter valid numeric values.")
        return

    # DICTIONARY: Store one student's information
    product = {
        "id": product_id,
        "name": name,
        "price": price,
        "brand": brand,
        "model": model
    }

    # LIST: Add the dictionary to the list
    products_dic.append(product)

    print("Product added successfully!")