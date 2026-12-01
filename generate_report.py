# FUNCTION: Generate report
from data_store import product_dic,find_product,get_product_identity,DEFAULT_MESSAGE
def generate_report():
    if not product_dic:
        print("No records available for the report.")
        return

    total_price = sum(
        product.get("price", 0)
        for product in product_dic
    )

    average_price = total_price / len(product_dic)

    # SET: Count unique departments
    category = {
        product["category"]
        for product in product_dic
        if product.get("category")
    }

    print("\n========== product REPORT ==========")
    print("Total product:", len(product_dic))
    print("Total Departments:", len(category))
    print(f"Average Price: {average_price:.2f}")

    top_product = max(
        product_dic,
        key=lambda product: product.get("price", 0)
    )

    print("Top product:", top_product["name"])
    print("Top Prices:", top_product["price"])