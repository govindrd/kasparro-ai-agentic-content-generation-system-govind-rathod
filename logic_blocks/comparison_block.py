def compare_products(product_a: dict, product_b: dict) -> dict:
    return {
        "price_comparison": {
            product_a["name"]: product_a["price"],
            product_b["name"]: product_b["price"]
        },
        "ingredient_difference": list(
            set(product_a["ingredients"]) ^ set(product_b["ingredients"])
        )
    }
