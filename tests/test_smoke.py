from pathlib import Path

def test_intent_demo_contract():
    html = (Path(__file__).parents[1] / "index.html").read_text(encoding="utf-8")
    assert "Language Intent Router" in html
    assert "id=\"run\"" in html
    assert "intent" in html
    assert "PLACEHOLDER" not in html
