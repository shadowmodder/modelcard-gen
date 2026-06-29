"""CLI: modelcard-gen config.json -o CARD.md"""
from __future__ import annotations
import argparse
import sys
from .core import render_file


def main(argv=None):
    p = argparse.ArgumentParser(prog="modelcard-gen", description="Generate a Model Card (markdown) from a JSON config.")
    p.add_argument("config")
    p.add_argument("-o", "--out", default=None)
    a = p.parse_args(argv)
    md = render_file(a.config)
    if a.out:
        with open(a.out, "w") as f:
            f.write(md)
    else:
        sys.stdout.write(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
