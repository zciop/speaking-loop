from speaking_loop.characters import CHARACTERS, learning_direction

def test_character_guidance_shares_only_curriculum_metadata():
    plan = {"goal":"travel","level":"starter","minutes":10,
            "follow_up":{"kind":"voice_review","reference":"private sentence"},
            "history":["private dialogue"]}
    results = [learning_direction(c, plan) for c in CHARACTERS]
    assert len({r["approach"] for r in results}) == len(CHARACTERS)
    for r in results:
        assert r["follow_up_kind"] == "voice_review"
        assert r["scope"] == "curriculum_metadata_only"
        assert "private" not in str(r)
