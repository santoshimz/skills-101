# Contributing

Thanks for contributing to `cropping-images`.

## Local Setup

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m pip install -e ".[dev]"
```

### Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install -e ".[dev]"
```

## Before Opening A PR

Run:

### macOS / Linux

```bash
python3 -m unittest discover -s tests -v
python3 -m ruff check .
```

### Windows PowerShell

```powershell
python -m unittest discover -s tests -v
python -m ruff check .
```

### macOS Optional Shortcut

If you are on macOS, you can also use the `Makefile`:

```bash
make install-dev
make check
```

## Contribution Guidelines

- Keep changes small and focused.
- Add or update tests when behavior changes.
- Update `README.md` if usage changes.
- Use clear commit messages and PR descriptions.

## Reporting Bugs

Please include:

- What you expected
- What happened instead
- Your OS and Python version
- A sample command or screenshot set if relevant
