from src.backend import ask


def test_result_has_the_agreed_fields():
    result = ask("What is eating my maize leaves?")
    assert set(result) == {"answer", "sources", "warning", "found"}
    assert result["found"] is True


def test_empty_question_is_not_found():
    result = ask("   ")
    assert result["found"] is False
    assert result["sources"] == []