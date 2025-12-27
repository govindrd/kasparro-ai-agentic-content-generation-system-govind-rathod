def generate_benefits_block(product: dict) -> list:
    return [
        f"Helps with {benefit.lower()}."
        for benefit in product["benefits"]
    ]
