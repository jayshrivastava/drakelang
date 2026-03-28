# drakelang

`drakelang` is a tiny Toronto-slang / Drake-inspired programming language built
in Python with TatSu.

Source files use the `.drk` extension and compile to an interpreted runtime.
There is also a bundled `drake` executable for running programs directly.

## Example

```drake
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
```

## Supported Features

- Numbers and strings
- Variables
- Function definitions and calls
- `if` / `else`
- `while`
- Arithmetic: `+`, `-`, `*`, `/`
- Comparisons: `==`, `!=`, `>`, `<`, `>=`, `<=`

## Run From Python

Run the sample:

```bash
python3 -m drakelang example.drk
```

Run tests:

```bash
PYTHONPATH=. python3 -m unittest discover -s tests -q
```

## Build The `drake` Binary

Install PyInstaller if needed:

```bash
python3 -m pip install --user PyInstaller
```

Build:

```bash
PYINSTALLER_CONFIG_DIR=/Users/jayants/code/drakelang/.pyinstaller-cache ./build_binary.sh
```

Output:

```bash
dist/drake
dist/drake_app/drake
```

`dist/drake` is the launcher you should add to your `PATH`. It delegates to the
faster onedir binary in `dist/drake_app/drake`.

## Add `drake` To Your PATH

For `zsh`, add this to `~/.zshrc`:

```bash
export PATH="/Users/jayants/code/drakelang/dist:$PATH"
```

Reload:

```bash
source ~/.zshrc
hash -r
```

Then run:

```bash
drake
drake /Users/jayants/code/drakelang/example.drk
```

## Project Layout

- `drakelang/grammar.ebnf`: TatSu grammar
- `drakelang/parser.py`: parse + AST conversion
- `drakelang/runtime.py`: interpreter
- `drakelang/__main__.py`: CLI entrypoint and landing page
- `example.drk`: sample Toronto-themed program
- `build_binary.sh`: PyInstaller build wrapper

## Author

Jayant Shrivastava
