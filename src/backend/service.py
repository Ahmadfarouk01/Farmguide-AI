from .schemas import AskResult


def ask(question: str) -> AskResult:
    """Answer a farming question. FAKE for now: real data and model come later."""
    question = question.strip()

    if not question:
        return {
            "answer": "Please type a question.",
            "sources": [],
            "warning": None,
            "found": False,
        }

    return {
        "answer": f"[TEST ANSWER] You asked: {question}",
        "sources": [{"title": "Example source", "url": "https://example.com"}],
        "warning": "This is a test warning.",
        "found": True,
    }