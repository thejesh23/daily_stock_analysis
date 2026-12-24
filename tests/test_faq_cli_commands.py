# -*- coding: utf-8 -*-
"""Every ``python main.py ...`` command shown in the FAQ must be accepted by the CLI parser."""

import re
import shlex
from pathlib import Path

import pytest

from main import parse_arguments


PROJECT_ROOT = Path(__file__).resolve().parents[1]
FAQ_DOCS = ("docs/FAQ.md", "docs/FAQ_EN.md")
# Inline (`python main.py --doctor`) or a code-block line (python main.py --x  # note).
_MAIN_PY_COMMAND = re.compile(r"python3? main\.py([^`\n]*)")


def _main_py_argv(doc: str):
    text = (PROJECT_ROOT / doc).read_text(encoding="utf-8")
    return [
        shlex.split(match.group(1).split("#", 1)[0])
        for match in _MAIN_PY_COMMAND.finditer(text)
    ]


@pytest.mark.parametrize("doc", FAQ_DOCS)
def test_faq_main_py_commands_are_valid_cli_arguments(doc: str) -> None:
    commands = _main_py_argv(doc)
    assert commands, f"{doc} no longer documents any python main.py command"
    for argv in commands:
        try:
            parse_arguments(argv)
        except SystemExit as exc:
            pytest.fail(f"{doc}: `python main.py {' '.join(argv)}` is rejected by main.py (exit {exc.code})")


def test_faq_market_review_only_answer_uses_market_review_flag() -> None:
    for doc in FAQ_DOCS:
        assert ["--market-review"] in _main_py_argv(doc), doc
