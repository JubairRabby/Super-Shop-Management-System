# FUNCTION: Add a new student
from data_store import product_dic,find_product,get_product_identity,DEFAULT_MESSAGE
def add_product():
    print("\n--- Add New Product ---")

    product_id = input("Enter product ID: ").strip()

    if not product_id:
        print("product ID cannot be empty.")
        return

    if find_product(product_id) is not None:
        print("This product ID already exists!")
        return

    name = input("Enter Name: ").strip()
    category = input("Enter Category: ").strip()

    try:
        price = int(input("Enter Price: "))
        discount_price = float(input("Discount Price: "))

        # if age <= 0 or not 0 <= marks <= 100:
        #     print("Invalid age or marks.")
        #     return

    except ValueError:
        print("Please enter valid numeric values.")
        return

    # DICTIONARY: Store one student's information
    product = {
        "id": product_id,
        "name": name,
        "price": price,
        "discount_price": discount_price,
        "category": category
    }

    # LIST: Add the dictionary to the list
    product_dic.append(product)

    print("product added successfully!")