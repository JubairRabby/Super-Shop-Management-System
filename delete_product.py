# FUNCTION: Delete product
from data_store import product_dic,find_product,get_product_identity,DEFAULT_MESSAGE
def delete_product():
    product_id = input("Enter product ID to delete: ").strip()
    product = find_product(product_id)

    if product is None:
        print(DEFAULT_MESSAGE)
        return

    product_dic.remove(product)
    print("product deleted successfully!")
