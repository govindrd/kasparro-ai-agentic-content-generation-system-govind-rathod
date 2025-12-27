from templates.faq_template import faq_template

class FAQAgent:
    def build(self, questions: dict, product: dict) -> dict:
        qa_pairs = []

        for category, qs in questions.items():
            for q in qs[:1]:
                qa_pairs.append({
                    "category": category,
                    "question": q,
                    "answer": f"This answer is based on {product['name']} details."
                })

        return faq_template(qa_pairs)
