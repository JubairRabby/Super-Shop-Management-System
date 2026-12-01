
# FUNCTION: Display all product
from data_store import product_dic,find_product,get_product_identity,DEFAULT_MESSAGE
def display_product():
    if not product_dic:
        print("No product records available.")
        return

    print("\n========== product LIST ==========")

    for product in product_dic:
        identity = get_product_identity(product)

        print(
            f"ID: {identity[0]} | "
            f"Name: {identity[1]} | "
            f"Category: "
            f"{product.get('category', DEFAULT_MESSAGE)} | "
            f"Price: {product.get('price', DEFAULT_MESSAGE)}"
        )
