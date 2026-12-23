# ApodBackgroundSetter

[![tests](https://github.com/tjh90/ApodBackgroundSetter/actions/workflows/build.yml/badge.svg?branch=main&event=push)](https://github.com/tjh90/ApodBackgroundSetter/actions/workflows/build.yml)

Sets a desktop background to the [Astronomy Picture of the Day](https://science.nasa.gov/apod).

## Getting Started

Pictures are fetched from the [APOD Basic JSON API](https://science.nasa.gov/wp-json/wp/v2/apod-basic).

## Prerequisites

- Python 3.14+ (uv will download it if needed)
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- [feh](https://feh.finalrewind.org) (Linux only)

## Running

1. Clone the repository:

    ```bash
    git clone https://github.com/tjh90/ApodBackgroundSetter.git
    cd ApodBackgroundSetter
    ```

2. Run the following from a terminal in the repo root:

    ```bash
    uv run src/ApodBackgroundSetter.py
    ```

The picture is saved to a per-user data directory:

- Windows: `%LOCALAPPDATA%\ApodBackgroundSetter`
- Linux: `~/.local/share/ApodBackgroundSetter` (or under `$XDG_DATA_HOME`, if set)

If the day's APOD is not an image (for example, a video), the background is left unchanged.

## Testing

Tests live in [`tests/`](./tests) and use [pytest](https://docs.pytest.org). `uv run` will
create the virtual environment and install the dev dependencies on first use.

Run the full suite from the repo root:

```bash
uv run pytest -v
```

Run a single test, file, or match by expression:

```bash
uv run pytest tests/test_apod_api_request.py
uv run pytest -k GetApodImageUrlTest
```

## Linting

Linting is handled by [ruff](https://docs.astral.sh/ruff). To run the linter manually:

```bash
uv run ruff check .
```

Most findings are auto-fixable:

```bash
uv run ruff check --fix .
```
