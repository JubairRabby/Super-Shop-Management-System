# FUNCTION: Update product marks
from data_store import product_dic,find_product,get_product_identity,DEFAULT_MESSAGE
def update_product():
    product_id = input("Enter product ID: ").strip()
    product = find_product(product_id)

    if product is None:
        print(DEFAULT_MESSAGE)
        return

    try:
        price = float(input("Enter New price : "))

        # if not 0 <= marks <= 100:
        #     print("Marks must be between 0 and 100.")
        #     return

    except ValueError:
        print("Please enter a valid number.")
        return

    product["price"] = price
    print("Prices updated successfully!")