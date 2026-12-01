# Advent of Code

All my [Advent of Code](https://adventofcode.com) solutions, one folder per year (`<year>/dayXX/`).
Each year keeps its own `template/` and layout, so changing the template later doesn't touch earlier years.

| Year | Language(s) | Nix |
| ---- | ----------- | --- |
| [2019](2019) | C++ | |
| [2020](2020) | Python, C, Java | |
| [2021](2021) | Python, Java | |
| [2022](2022) | Python, Rust | |
| [2023](2023) | Python, C | |
| [2024](2024) | Python, C++ | |
| [2025](2025) | Python | ✓ |

## Nix

A year uses nix when it has a `<year>/default.nix`. The top-level flake picks those up automatically:

```bash
nix run .#2025.day01.python        # run on input.txt
nix run .#2025.day01.python-test   # run on test.txt
nix run .#2025.new-day             # copy 2025/template to the next dayXX
```

## Starting a new year

Copy the previous year's nix file and template, then change whatever you like in the new year's copy:

```bash
mkdir 2026 && cp -r 2025/default.nix 2025/template 2026/ && git add 2026
nix run .#2026.new-day
```

(The flake only sees files git knows about, so `git add` new folders before `nix run`.)
