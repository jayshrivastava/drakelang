import io
import unittest
from contextlib import redirect_stdout

from drakelang.__main__ import render_landing_page
from drakelang.parser import parse_program
from drakelang.runtime import Interpreter


def run_source(source: str) -> str:
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        program = parse_program(source)
        Interpreter().run(program)
    return buffer.getvalue()


class DrakeLangTests(unittest.TestCase):
    def test_landing_page_contains_metadata(self):
        output = render_landing_page()
        self.assertIn("drake", output)
        self.assertIn("version: 0.1.0", output)
        self.assertIn("author: Jayant Shrivastava", output)
        self.assertIn("usage: drake <file.drk>", output)

    def test_example_program_runs(self):
        source = """
wagwan main

lowe artist = "Drake" fam
lowe borough = "Scarborough" styll
lowe late_night_stops = 4 fam

motive sauga(tings: name) {
  sayless "wagwan " + name fam
  sayless "link at square one after the studio" styll
}

motive yorkdale(tings: msg, times) {
  lowe i = 0 fam
  while i < times run it {
    sayless msg fam
    lowe i = i + 1 styll
  } bare times
  r u dumb i fam
}

motive sixbuzz(tings: side) {
  if side == "Scarborough" mans are blessed {
    sayless "mandem posted by kennedy station" fam
  } mans are vexed {
    sayless "downtown move still works" styll
  }
}

reach sauga(artist) fam
reach sixbuzz(borough) fam
lowe laps = reach yorkdale("late night mission to yorkdale then ossington", late_night_stops) styll

if laps > 3 mans are blessed {
  sayless "ovo tour of the city complete" fam
} mans are vexed {
  sayless "city run got cut short" styll
}
"""
        self.assertEqual(
            run_source(source),
            "wagwan Drake\n"
            "link at square one after the studio\n"
            "mandem posted by kennedy station\n"
            "late night mission to yorkdale then ossington\n"
            "late night mission to yorkdale then ossington\n"
            "late night mission to yorkdale then ossington\n"
            "late night mission to yorkdale then ossington\n"
            "ovo tour of the city complete\n",
        )

    def test_missing_terminator_fails(self):
        source = """
wagwan main
lowe x = 1
"""
        with self.assertRaises(Exception):
            parse_program(source)


if __name__ == "__main__":
    unittest.main()
