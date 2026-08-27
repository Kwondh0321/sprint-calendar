# sprint-calendar

[한국어](README.md)

Generate numbered sprint date ranges from a start date.

A small, dependency-free Python command-line tool that does one job well:
**generate sprint dates**.

## Highlights

- Focused CLI with predictable text output
- Python standard library only at runtime
- Importable core functions for reuse in scripts
- Unit tests and GitHub Actions CI

## Requirements

Python 3.11 or newer.

## Install

~~~bash
git clone https://github.com/Kwondh0321/sprint-calendar.git
cd sprint-calendar
python -m pip install .
~~~

For an isolated command-line installation, pipx install . also works.

## Quick start

~~~bash
sprint-calendar 2026-09-01 --length 14 --count 6
~~~

Run sprint-calendar --help for every option.

## Development

~~~bash
python -m unittest discover -s tests -v
python sprint_calendar.py --help
~~~

## Scope

This repository intentionally stays small. It favors transparent behavior,
standard formats, and composability with shell pipelines over a large
dependency tree or an interactive interface.

## License

MIT
