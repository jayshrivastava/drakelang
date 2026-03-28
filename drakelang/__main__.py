from __future__ import annotations

import argparse
import sys
from importlib.resources import files
from pathlib import Path

from tatsu.exceptions import FailedParse

from drakelang import __author__, __version__
from drakelang.parser import parse_program
from drakelang.runtime import DrakeRuntimeError, Interpreter


def render_landing_page() -> str:
    ascii_art = files("drakelang").joinpath("drake_small_ascii.txt").read_text()
    return "\n".join(
        [
            ascii_art.rstrip(),
            "",
            "drake",
            f"version: {__version__}",
            f"author: {__author__}",
            "runtime: Python + TatSu",
            "usage: drake <file.drk>",
        ]
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="drake")
    parser.add_argument("source", nargs="?", help="Path to a .drk source file")
    args = parser.parse_args(argv)

    if args.source is None:
        print(render_landing_page())
        return 0

    path = Path(args.source)
    source = path.read_text()

    try:
        program = parse_program(source)
        Interpreter().run(program)
    except FailedParse as exc:
        print(f"Parse error: {exc}", file=sys.stderr)
        return 1
    except DrakeRuntimeError as exc:
        print(f"Runtime error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
