# ==========================================
# PROJECT: STUDENT MANAGEMENT SYSTEM
# Concepts: List, Tuple, Set, Dictionary, Function
# ==========================================

# LIST: Store multiple student records
product_dic = [
    {
        "id": "S101",
        "name": "Catbarry",
        "price": 210,
        "category": "grocery item",
        "discount_price": 200
    },
    {
        "id": "102",
        "name": "Rice",
        "price": 75,
        "category": "grocery item",
        "discount_price": 70
    },
    {
        "id": "S103",
        "name": "Yahama R-15",
        "price": 655000,
        "category": "Bike",
        "discount_price": 650000
    },
    {
        "id": "S104",
        "name": "Apple Macbook",
        "price": 210000,
        "category": "Laptop",
        "discount_price": 200000
    },
    {
        "id": "S105",
        "name": "Walton Air Condition",
        "price": 110000,
        "category": "AC",
        "discount_price": 100000
    }

]

# Fixed message for missing data
DEFAULT_MESSAGE = "Data Not Found"


# FUNCTION: Find student by ID
def find_product(product_id):
    for product in product_dic:
        if product["id"].lower() == product_id.lower():
            return product

    return None


# FUNCTION + TUPLE: Return fixed identity information
def get_product_identity(product):
    return (product["id"], product["name"])