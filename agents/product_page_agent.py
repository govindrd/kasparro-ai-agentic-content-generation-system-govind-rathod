from templates.product_template import product_page_template
from logic_blocks.benefits_block import generate_benefits_block
from logic_blocks.usage_block import generate_usage_block
from logic_blocks.safety_block import generate_safety_block

class ProductPageAgent:
    def build(self, product: dict) -> dict:
        benefits = generate_benefits_block(product)
        usage = generate_usage_block(product)
        safety = generate_safety_block(product)

        return product_page_template(
            product=product,
            benefits=benefits,
            usage=usage,
            safety=safety
        )
