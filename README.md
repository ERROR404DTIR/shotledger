# shotledger

A lightweight production log for tracking takes, camera setups and continuity notes. It turns a daily shot CSV into a readable report for editors and script supervisors.

![Workflow](assets/flow.svg)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![MIT](https://img.shields.io/badge/License-MIT-green) ![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-brightgreen)

## Features

- Groups takes by scene and shot
- Highlights duplicate scene/take/shot identifiers
- Reports missing lens or camera setup information
- Exports a Markdown report and preserves the original CSV

## Requirements

Python 3.10 or newer. No third-party packages are required.

## Run

```bash
python3 main.py --help
```

## Example

```bash
python3 main.py examples/shots.csv --report daily-report.md
```

## Tests

```bash
python3 -m unittest discover -v
```

## Project layout

```text
main.py · tests/test_main.py · assets/flow.svg
.github/workflows/test.yml
LICENSE
```

## Data and privacy

The program reads local files only. It does not upload records or call a hosted API.

## Contributing

Please include a reproducible example with bug reports. Run the test suite before opening a pull request.

## License

MIT. See [LICENSE](LICENSE).
