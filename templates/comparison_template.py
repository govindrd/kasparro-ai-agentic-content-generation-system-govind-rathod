def comparison_template(product_a: dict, product_b: dict, comparison: dict) -> dict:
    return {
        "page_type": "comparison",
        "product_a": product_a["name"],
        "product_b": product_b["name"],
        "comparison": comparison
    }
