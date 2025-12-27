def product_page_template(product: dict, benefits: list, usage: str, safety: str) -> dict:
    return {
        "page_type": "product_page",
        "name": product["name"],
        "concentration": product["concentration"],
        "skin_type": product["skin_type"],
        "ingredients": product["ingredients"],
        "benefits": benefits,
        "how_to_use": usage,
        "side_effects": safety,
        "price": product["price"]
    }
