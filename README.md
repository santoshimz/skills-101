# `manual-screenshot-folder`

Standalone package for the manual screenshot workflow used in this project.

It bundles:

- `SKILL.md` for Cursor skill usage
- `manual_screenshot_folder.py` for the actual crop/rename/cleanup workflow
- `requirements.txt` for the Python dependency
- `pyproject.toml` for installable packaging and a CLI entrypoint

## What It Does

Given a folder containing 5 local screenshots, the script will:

1. detect and crop each image down to the visible video frame
2. write `1.jpg` through `5.jpg`
3. write `meta-data.json`
4. delete the original source screenshots after validation

## Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Or install it as a package:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install .
```

## Usage

```bash
python3 manual_screenshot_folder.py --folder ppc/1396 --movie "Sardaar Gabbar Singh"
```

If installed with `pip install .`, you can also run:

```bash
manual-screenshot-folder --folder ppc/1396 --movie "Sardaar Gabbar Singh"
```

Keep originals instead of deleting them:

```bash
python3 manual_screenshot_folder.py --folder ppc/1396 --movie "Sardaar Gabbar Singh" --keep-originals
```

## Skill Usage In Cursor

If you are publishing this as a Cursor skill, the user does not need to know the Python command. They can invoke it with a natural-language request.

Use this format:

```text
I kept 5 screenshots in `ppc/1402`. Use movie name `Jalsa` and convert them to 1.jpg to 5.jpg with meta-data.json.
```

## Examples

Example 1:

```text
I kept 5 screenshots in `ppc/1402`. Use movie name `Jalsa` and convert them to 1.jpg to 5.jpg with meta-data.json.
```

Example 2:

```text
I kept 5 screenshots in `ppc/1396`. Use movie name `Sardaar Gabbar Singh` and convert them to 1.jpg to 5.jpg with meta-data.json.
```

Example 3:

```text
I kept 5 screenshots in `ppc/1402`. Use movie name `Jalsa`, crop them to the visible movie frame, create 1.jpg to 5.jpg and meta-data.json, and delete the original Screenshot files afterward.
```

Example 4:

```text
process-screenshot-folder
folder: ppc/1402
movie: Jalsa
```

## Example Folder Output

Before:

```text
ppc/1402/
  Screenshot 2026-03-17 at 11.15.06 PM.png
  Screenshot 2026-03-17 at 11.15.11 PM.png
  Screenshot 2026-03-17 at 11.15.24 PM.png
  Screenshot 2026-03-17 at 11.15.47 PM.png
  Screenshot 2026-03-17 at 11.15.55 PM.png
```

After:

```text
ppc/1402/
  1.jpg
  2.jpg
  3.jpg
  4.jpg
  5.jpg
  meta-data.json
```

## Example Folder Using The Shared Images

These are the exact five image files you shared, shown as an example input folder:

They now live in the package here:

```text
manual-screenshot-folder/examples/ppc/1402/
```

```text
manual-screenshot-folder/examples/ppc/1402/
  Screenshot_2026-03-17_at_11.15.06_PM-911e3f61-4891-4235-b068-9719e9fa5275.png
  Screenshot_2026-03-17_at_11.15.11_PM-fa7e058d-8c04-4958-b52c-168a56311347.png
  Screenshot_2026-03-17_at_11.15.24_PM-b9570bcc-a3a8-4540-8667-4f0dca0da75b.png
  Screenshot_2026-03-17_at_11.15.47_PM-6ea97c9f-0b4d-4c28-9338-5cf5793e4318.png
  Screenshot_2026-03-17_at_11.15.55_PM-4e8bd46f-a7da-43dd-81ff-79e5d2def48e.png
```

Prompt for that folder:

```text
I kept 5 screenshots in `ppc/1402`. Use movie name `Jalsa` and convert them to 1.jpg to 5.jpg with meta-data.json.
```

Expected result:

```text
ppc/1402/
  1.jpg
  2.jpg
  3.jpg
  4.jpg
  5.jpg
  meta-data.json
```

Alternative format:

```text
process-screenshot-folder
folder: ppc/1402
movie: Jalsa
```

## What The Raw Screenshots Usually Look Like

Typical input screenshots may still include:

- the YouTube title bar at the top
- the progress bar and control strip at the bottom
- corner overlays or temporary popups
- in-video channel or studio watermarks

The script is meant to crop away the player chrome and keep only the visible movie frame.

## Expected Folder Input

The folder should contain exactly 5 source images. The script prefers files whose names start with `Screenshot`, but it can also process any 5 non-output image files in the directory.

## Output

The script creates:

- `1.jpg`
- `2.jpg`
- `3.jpg`
- `4.jpg`
- `5.jpg`
- `meta-data.json`

The metadata format is:

```json
{
    "movie": "Movie Title",
    "contributor": "",
    "twitterId": ""
}
```

## Publish

This folder is self-contained, so you can publish just `manual-screenshot-folder/` to GitHub.

## Notes

No open-source license file has been added yet, since that choice should match how you want to publish the project.
