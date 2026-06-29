from modelcardgen.core import render


def test_render_sections_and_metric_table():
    cfg = {
        "name": "Fraud Scorer", "version": "1.2",
        "description": "Detects fraudulent signups.",
        "intended_use": ["onboarding risk scoring"],
        "metrics": {"roc_auc": 0.97, "precision": 0.91},
        "limitations": ["English documents only"],
    }
    md = render(cfg)
    assert "# Model Card: Fraud Scorer (v1.2)" in md
    assert "## Metrics" in md and "| roc_auc | 0.97 |" in md
    assert "## Intended Use" in md and "- onboarding risk scoring" in md
    assert "## Limitations" in md
