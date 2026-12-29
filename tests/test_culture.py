import pytest
from speaking_loop.core import LANGUAGES
from speaking_loop.culture import CONTEXT, cultural_context
from speaking_loop.lessons import lesson

@pytest.mark.parametrize("target", list(LANGUAGES))
@pytest.mark.parametrize("context", list(CONTEXT))
def test_culture_preserves_existing_examples(target, context):
    result = cultural_context(target, context)
    assert result["example"] == lesson(target, context)["example"]
    assert result["register"] and result["guidance"]
    assert result["review_status"] == "not_native_reviewed"
    assert "not universal" in result["caveat"]

def test_unsupported_culture():
    with pytest.raises(ValueError):
        cultural_context("invalid", "hotel")
    with pytest.raises(ValueError):
        cultural_context("en", "invalid")
