

# ==========================================
# PROJECT: STUDENT MANAGEMENT SYSTEM
# Concepts: List, Tuple, Set, Dictionary, Function
# ==========================================

# LIST: Store multiple student records
products_dic = [
    {
        "id": "S101",
        "name": "Monitor",
        "price": 7000,
        "brand": "HP",
        "model": "s1h87kd"
    },
    {
        "id": "S102",
        "name": "Processor",
        "price": 17000,
        "brand": "Intel",
        "model": "i7-12700 (2.10 GHz)"
    },
    {
        "id": "S103",
        "name": "Mouse",
        "price": 60000,
        "brand": "A4TECH",
        "model": "OP-720"
    },
    {
        "id": "S104",
        "name": "Keyboard",
        "price": 4444,
        "brand": "A4TECH",
        "model": "op-420"
    },
    {
        "id": "S105",
        "name": "UPS",
        "price": 5555,
        "brand": "HP",
        "model": "UB-6320"
    }
]

# Fixed message for missing data
DEFAULT_MESSAGE = "Data Not Available"

# FUNCTION: Find student by ID
def find_product(product_id):
    for product in products_dic:
        if product["id"].lower() == product_id.lower():
            return product

    return None

# FUNCTION + TUPLE: Return fixed identity information
def get_product_identity(product):
    return (product["id"], product["name"])