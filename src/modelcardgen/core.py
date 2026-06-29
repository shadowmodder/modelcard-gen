"""Render a structured model card to markdown. Stdlib only."""
from __future__ import annotations
import json

SECTIONS = [
    ("model_details", "Model Details"),
    ("intended_use", "Intended Use"),
    ("training_data", "Training Data"),
    ("evaluation_data", "Evaluation Data"),
    ("metrics", "Metrics"),
    ("limitations", "Limitations"),
    ("ethical_considerations", "Ethical Considerations"),
]


def _render_value(v):
    if isinstance(v, dict):
        if v and all(not isinstance(x, (dict, list)) for x in v.values()):
            lines = ["| Metric | Value |", "|---|---|"]
            lines += [f"| {k} | {val} |" for k, val in v.items()]
            return "\n".join(lines)
        return "\n".join(f"- **{k}**: {_render_value(val)}" for k, val in v.items())
    if isinstance(v, list):
        return "\n".join(f"- {item}" for item in v)
    return str(v)


def render(config):
    name = config.get("name", "Unnamed Model")
    version = config.get("version", "")
    out = [f"# Model Card: {name}" + (f" (v{version})" if version else ""), ""]
    if "description" in config:
        out += [config["description"], ""]
    for key, heading in SECTIONS:
        if key in config:
            out += [f"## {heading}", _render_value(config[key]), ""]
    return "\n".join(out).rstrip() + "\n"


def render_file(path):
    with open(path) as f:
        return render(json.load(f))
