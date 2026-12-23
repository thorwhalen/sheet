# About this build

This documentation was built on **2026-12-23 21:51 UTC** from commit edc3b77 on branch master, for **sheet 0.0.5** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.0.5) is behind the latest release on PyPI (0.0.6): `pip install sheet` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | edc3b77d7628a832274b8254c6d9fa19c8006d46 |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/sheet      |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/sheet                                                              |
| Run          | 51446215668                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | edc3b77d7628a832274b8254c6d9fa19c8006d46 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme sphinxawesome_theme) |
| accent        | #5b5e00                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.0.6, newer than the documented version (0.0.5).

## Reproduce

```bash
git clone https://github.com/thorwhalen/sheet && cd sheet
git checkout edc3b77d7628a832274b8254c6d9fa19c8006d46
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
