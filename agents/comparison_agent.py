from logic_blocks.comparison_block import compare_products
from templates.comparison_template import comparison_template

class ComparisonAgent:
    def build(self, product_a: dict) -> dict:
        product_b = {
            "name": "RadiancePlus Serum",
            "ingredients": ["Vitamin C", "Niacinamide"],
            "benefits": ["Glow", "Even tone"],
            "price": 799
        }

        comparison = compare_products(product_a, product_b)

        return comparison_template(product_a, product_b, comparison)
