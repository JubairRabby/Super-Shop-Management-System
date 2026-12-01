# FUNCTION: Search product
from data_store import product_dic,find_product,get_product_identity,DEFAULT_MESSAGE
def search_product():
    product_id = input("Enter product ID to search: ").strip()
    product = find_product(product_id)

    if product is None:
        print(DEFAULT_MESSAGE)
        return

    identity = get_product_identity(product)

    print("\n--- product Found ---")
    print("ID:", identity[0])
    print("Name:", identity[1])
    print("Price:", product.get("price", DEFAULT_MESSAGE))
    print("Category:",
          product.get("category", DEFAULT_MESSAGE))
    print("Discount_Price:", product.get("discount_price", DEFAULT_MESSAGE))