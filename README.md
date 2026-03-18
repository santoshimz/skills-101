# Skills 101: Cropping Images

![Skills 101 Cropping Images doodle](./examples/readme-assets/skills-101-cropping-images-doodle.png)

[![CI](https://github.com/santoshimz/skills-examples/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/santoshimz/skills-examples/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](./LICENSE)

This is a small, practical `Skills 101` example.

It shows how a good skill turns a natural request into a repeatable workflow with a clean, predictable output.

## Table Of Contents

- [What is a skill?](#what-is-a-skill)
- [Why is this a good skill example](#why-this-is-a-good-skill-example)
- [What does this skill teach](#what-the-skill-teaches)
- [Use this concept in other areas](#use-this-concept-in-other-areas)
- [What goes in](#what-goes-in)
- [What comes out](#what-comes-out)
- [Before and after](#before-and-after)
- [Requirements](#requirements)
- [About Pillow](#about-pillow)
- [Install Python 3](#install-python-3)
- [Quick start](#quick-start)
- [Install as a CLI](#install-as-a-cli)
- [Run tests](#run-tests)
- [Run quality checks](#run-quality-checks)
- [Where to keep the skill](#where-to-keep-the-skill)
- [Skill usage](#skill-usage)
- [Does it work on macOS, Linux, And Windows?](#does-it-work-on-macos-linux-and-windows)
- [How do we guarantee Linux And Windows Support?](#how-do-we-guarantee-linux-and-windows-support)
- [Project anatomy](#project-anatomy)
- [Community files](#community-files)

## What is a skill?

A skill is a reusable set of instructions that teaches an AI agent how to handle a specific task.

Instead of rewriting the same workflow in every chat, you package the task once and let the agent reuse it when needed.

If you want the full concept and official guidance, see Anthropic's documentation on [Claude Code skills](https://docs.claude.com/en/docs/claude-code/skills).

Turn 5 raw screenshots into a clean folder:

- Crops to the visible video frame
- Saves `1.jpg` to `5.jpg`
- Creates `meta-data.json`
- Deletes the original screenshots by default

Simple in, clean out.

## Why is this a good skill example

This project works well as a `Skills 101` example because it is:

- Easy to explain
- Easy to test
- Easy to verify
- Useful in the real world

The user can ask for the task in plain English, and the result still follows a strict output format every time.

## What does this skill teach

This example shows the core idea behind a skill:

- Take a natural-language request
- Map it to a repeatable process
- Validate the input
- Produce standard output

In this case, the workflow:

- Crops screenshots to the visible video frame
- Writes `1.jpg` to `5.jpg`
- Creates `meta-data.json`
- Removes the original screenshots

That is what makes a skill useful. The instructions are reusable, not re-written in every chat.

## Use this concept in other areas

The same skill pattern can be used in many other image workflows.

For example, you could create skills to:

- Change black and white images into color photos
- Add Instagram-style filters to photos
- Add text overlays to images
- Resize and compress images for the web
- Add watermarks to a batch of images
- Convert images from one format to another

The idea stays the same:

- Define the input clearly
- Define the output clearly
- Turn the workflow into reusable instructions

## What goes in

Put exactly 5 screenshots in one folder.

```text
ppc/1402/
  Screenshot 2026-03-17 at 11.15.06 PM.png
  Screenshot 2026-03-17 at 11.15.11 PM.png
  Screenshot 2026-03-17 at 11.15.24 PM.png
  Screenshot 2026-03-17 at 11.15.47 PM.png
  Screenshot 2026-03-17 at 11.15.55 PM.png
```

## What comes out

```text
ppc/1402/
  1.jpg
  2.jpg
  3.jpg
  4.jpg
  5.jpg
  meta-data.json
```

`meta-data.json`:

```json
{
  "movie": "Movie Title",
  "contributor": "",
  "twitterId": ""
}
```

## Before and after

These raw screenshots are tracked in the remote repo under `examples/ppc/1402/`.
The processed images shown here are the matching cleaned outputs.

<table>
  <tr>
    <td align="center"><strong>Before</strong></td>
    <td align="center"><strong>After</strong></td>
  </tr>
  <tr>
    <td><img src="./examples/ppc/1402/Screenshot_2026-03-17_at_11.15.06_PM-911e3f61-4891-4235-b068-9719e9fa5275.png" alt="Raw screenshot" width="440" /></td>
    <td><img src="./examples/readme-assets/processed-1.jpg" alt="Processed screenshot" width="440" /></td>
  </tr>
  <tr>
    <td><img src="./examples/ppc/1402/Screenshot_2026-03-17_at_11.15.11_PM-fa7e058d-8c04-4958-b52c-168a56311347.png" alt="Second raw screenshot" width="440" /></td>
    <td><img src="./examples/readme-assets/processed-2.jpg" alt="Second processed screenshot" width="440" /></td>
  </tr>
</table>

This visual diff is the best part of the example: the input is messy, the output is standardized, and the result is obvious at a glance.

## Requirements

- Python `3.10+`
- `Pillow`

## About Pillow

`Pillow` is the Python image library used by this project.

It is responsible for:

- Opening the screenshots
- Cropping the images
- Converting them to JPEG
- Saving the final output files

You do not need to install it manually if you follow the setup steps in this README.

It gets installed when you run:

```bash
python3 -m pip install -r requirements.txt
```

On Windows PowerShell, it gets installed when you run:

```powershell
python -m pip install -r requirements.txt
```

Those commands read `requirements.txt`, which includes `Pillow`, and install it automatically.

## Install Python 3

### macOS

Option 1:

```bash
brew install python
```

Option 2:

Download and install from [python.org](https://www.python.org/downloads/).

Check it:

```bash
python3 --version
```

### Linux

Ubuntu / Debian:

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip
```

Fedora:

```bash
sudo dnf install python3 python3-pip
```

Arch:

```bash
sudo pacman -S python python-pip
```

Check it:

```bash
python3 --version
```

### Windows

Option 1:

```powershell
winget install Python.Python.3.12
```

Option 2:

Download and install from [python.org](https://www.python.org/downloads/windows/).

Important: enable `Add Python to PATH` during install.

Check it:

```powershell
python --version
```

If `python` does not work, try:

```powershell
py --version
```

## Quick Start

### macOS / Linux

```bash
python3 -m venv .venv          # Create a local virtual environment
source .venv/bin/activate      # Activate it for this terminal session
python3 -m pip install -r requirements.txt
python3 cropping_images.py --folder ppc/1396 --movie "Sardaar Gabbar Singh"
```

Keep the original screenshots:

```bash
python3 cropping_images.py --folder ppc/1396 --movie "Sardaar Gabbar Singh" --keep-originals
```

### Windows PowerShell

```powershell
python -m venv .venv              # Create a local virtual environment
.venv\Scripts\Activate.ps1        # Activate it for this PowerShell session
python -m pip install -r requirements.txt
python cropping_images.py --folder ppc/1396 --movie "Sardaar Gabbar Singh"
```

Keep the original screenshots:

```powershell
python cropping_images.py --folder ppc/1396 --movie "Sardaar Gabbar Singh" --keep-originals
```

If your machine uses `py` instead of `python`, replace `python` with `py`.

## Install as a CLI

If you want a command instead of running the script directly:

### macOS / Linux

```bash
python3 -m venv .venv          # Create a local virtual environment
source .venv/bin/activate      # Activate it for this terminal session
python3 -m pip install .
cropping-images --folder ppc/1396 --movie "Sardaar Gabbar Singh"
```

### Windows

```powershell
python -m venv .venv              # Create a local virtual environment
.venv\Scripts\Activate.ps1        # Activate it for this PowerShell session
python -m pip install .
cropping-images --folder ppc/1396 --movie "Sardaar Gabbar Singh"
```

## Run tests

Run the tests after making code changes.

These tests use the bundled example screenshots and create temporary folders, so your sample files stay untouched.

### macOS / Linux

```bash
python3 -m unittest discover -s tests -v
```

### Windows PowerShell

```powershell
python -m unittest discover -s tests -v
```

If your machine uses `py` instead of `python`, replace `python` with `py`.

## Run quality checks

If you are changing the code, run both linting and tests before opening a PR.

### macOS / Linux

```bash
python3 -m pip install -e ".[dev]"
python3 -m ruff check .
python3 -m unittest discover -s tests -v
```

### Windows PowerShell

```powershell
python -m pip install -e ".[dev]"
python -m ruff check .
python -m unittest discover -s tests -v
```

You can also use the `Makefile` on macOS only:

```bash
make install-dev
make check
```

## Where to keep the skill

This repo keeps the skill here:

`./.agents/skills/cropping-images/SKILL.md`

That is the most portable choice because it follows the open Agent Skills layout.

If you want to use the same skill with other agents, use the location that matches the tool:

- Cursor: `.agents/skills/cropping-images/SKILL.md` or `.cursor/skills/cropping-images/SKILL.md`
- Claude Code: `.claude/skills/cropping-images/SKILL.md`
- GitHub Copilot: Use `.github/copilot-instructions.md`, `.github/instructions/*.instructions.md`, or `AGENTS.md` instead of `SKILL.md`
- Codex: Use `AGENTS.md` in the repo root or nested directories instead of `SKILL.md`
- Antigravity: Use `AGENTS.md` for shared rules and `GEMINI.md` for Antigravity-specific overrides

In short:

- Tools with skill folders use `SKILL.md`
- Tools with instruction files use `AGENTS.md` or their own config file

## Skill usage

If this is used as an agent skill, the user does not need to know the Python command.

They can simply say:

```text
I kept 5 screenshots in `ppc/1402`. Use movie name `Jalsa` and convert them to 1.jpg to 5.jpg with meta-data.json.
```

Other valid styles:

```text
I kept 5 screenshots in `ppc/1402`. Use movie name `Jalsa`, crop them to the visible movie frame, create 1.jpg to 5.jpg and meta-data.json, and delete the original Screenshot files afterward.
```

```text
process-screenshot-folder
folder: ppc/1402
movie: Jalsa
```

This is the main `Skills 101` idea:

- The user speaks naturally
- The skill knows the rules
- The output stays consistent

## Does it work on macOS, Linux, And Windows?

Yes, it is designed to.

Why:

- The code is pure Python
- It uses `pathlib`, which is cross-platform
- The only dependency is `Pillow`
- There are no macOS-only shell commands inside the script

## How do we guarantee Linux And Windows Support?

Docs help, but they do not guarantee anything.

A real guarantee needs testing on all three operating systems:

1. install Python `3.10+`
2. create a virtual environment
3. install the package
4. run the tool on a sample folder with 5 screenshots
5. verify that `1.jpg` to `5.jpg` and `meta-data.json` are created

Best practice: add CI that runs the same smoke test on:

- macOS
- Linux
- Windows

Until that is automated, the project is cross-platform by design, not guaranteed by proof.

## Project anatomy

The project has four key parts:

- `.agents/skills/cropping-images/SKILL.md` explains when the skill should be used
- `cropping_images.py` does the work
- `requirements.txt` lists the dependency
- `pyproject.toml` makes it installable as a package and CLI

This is also a useful `Skills 101` pattern:

- One file explains behavior
- One file runs the workflow
- One small dependency set supports it

## Community files

This project also includes the common open-source basics:

- `LICENSE`
- `CONTRIBUTING.md`
- `CHANGELOG.md`
- `CODE_OF_CONDUCT.md`
- `SECURITY.md`
- `.github/workflows/ci.yml`
