from data_store import product_dic,find_product,get_product_identity,DEFAULT_MESSAGE
# FUNCTION + SET: Show unique departments
def show_category():
    if not product_dic:
        print("No departments available.")
        return

    # SET: Automatically removes duplicates
    category = {
        product["category"]
        for product in product_dic
        if product.get("category")
    }

    print("\nUnique Departments:")

    for category in sorted(category):
        print("-", category)
