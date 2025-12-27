def faq_template(qa_pairs: list) -> dict:
    return {
        "page_type": "FAQ",
        "items": qa_pairs
    }
