import json
from data.product_input import PRODUCT_DATA
from agents.parser_agent import ProductParserAgent
from agents.question_agent import QuestionGenerationAgent
from agents.faq_agent import FAQAgent
from agents.product_page_agent import ProductPageAgent
from agents.comparison_agent import ComparisonAgent


def run_pipeline():
    product = ProductParserAgent(PRODUCT_DATA).parse()

    questions = QuestionGenerationAgent().generate()

    faq_page = FAQAgent().build(questions, product)
    product_page = ProductPageAgent().build(product)
    comparison_page = ComparisonAgent().build(product)

    with open("outputs/faq.json", "w") as f:
        json.dump(faq_page, f, indent=2)

    with open("outputs/product_page.json", "w") as f:
        json.dump(product_page, f, indent=2)

    with open("outputs/comparison_page.json", "w") as f:
        json.dump(comparison_page, f, indent=2)


if __name__ == "__main__":
    run_pipeline()
