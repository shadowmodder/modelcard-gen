"""modelcardgen: generate Model Card markdown from a small JSON config."""
from .core import render, render_file

__all__ = ["render", "render_file"]
__version__ = "0.1.0"
