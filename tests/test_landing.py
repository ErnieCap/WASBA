import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _landing_html(monkeypatch, live):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    if live is None:
        monkeypatch.delenv("KNOWLEDGE_BASE_LIVE", raising=False)
    else:
        monkeypatch.setenv("KNOWLEDGE_BASE_LIVE", live)
    sys.modules.pop("app", None)
    app = importlib.import_module("app")
    resp = app.app.test_client().get("/")
    assert resp.status_code == 200
    return " ".join(resp.get_data(as_text=True).split())


def test_default_off_shows_being_built(monkeypatch):
    html = _landing_html(monkeypatch, None)
    assert 'id="practitioner-approach"' in html
    assert "being built" in html
    assert "is drawn from a knowledge base" not in html


def test_switch_on_hides_being_built(monkeypatch):
    html = _landing_html(monkeypatch, "true")
    assert 'id="practitioner-approach"' in html
    assert "being built" not in html
    assert "is drawn from a knowledge base" in html


def test_wording_updates(monkeypatch):
    html = _landing_html(monkeypatch, None)
    assert "nineteen" not in html.lower()
    assert "19 years" not in html
    assert "20 years" in html
    assert "helped people" not in html.lower()
