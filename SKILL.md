---
name: manual-screenshot-folder
description: Converts 5 local screenshots in a folder into cropped `1.jpg` to `5.jpg` plus `meta-data.json`, then optionally deletes the original `Screenshot ...` files after validation.
---

# Manual Screenshot Folder

## Purpose

Use this skill when the user already has 5 local screenshots in a folder and wants them turned into the dataset format:

- `1.jpg`
- `2.jpg`
- `3.jpg`
- `4.jpg`
- `5.jpg`
- `meta-data.json`

This package includes a reusable Python CLI at `manual_screenshot_folder.py`.

## Expected Input

The user will usually provide:

- a folder path
- 5 screenshot files already present in that folder
- the movie name to write into `meta-data.json`

Example:

- folder: `ppc/1396`
- movie: `Sardaar Gabbar Singh`

## How To Use This Skill

The easiest way to invoke this skill is with a plain-English request that includes:

- the target folder
- the movie name
- the instruction to convert the screenshots into dataset format

This is the standard request style:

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

This also works:

```text
process-screenshot-folder
folder: ppc/1402
movie: Jalsa
```

## Output Rules

Create:

- `1.jpg`
- `2.jpg`
- `3.jpg`
- `4.jpg`
- `5.jpg`
- `meta-data.json`

Use this metadata structure:

```json
{
    "movie": "Movie Title",
    "contributor": "",
    "twitterId": ""
}
```

Keep `contributor` and `twitterId` as empty strings.

## Main Workflow

### 1. Inspect the folder

1. Confirm the target folder exists.
2. Confirm there are exactly 5 source screenshot files.
3. Prefer original files whose names start with `Screenshot`.

### 2. Convert screenshots

Run:

```bash
python3 manual_screenshot_folder.py --folder ppc/1396 --movie "Sardaar Gabbar Singh"
```

This will:

- crop each source image to the visible video frame
- convert outputs to RGB JPG
- save them as `1.jpg` to `5.jpg`
- create `meta-data.json`
- delete the original source screenshots after validation

If crop quality is uncertain, prefer:

```bash
python3 manual_screenshot_folder.py --folder ppc/1396 --movie "Sardaar Gabbar Singh" --keep-originals
```

To keep the source screenshots:

```bash
python3 manual_screenshot_folder.py --folder ppc/1396 --movie "Sardaar Gabbar Singh" --keep-originals
```

### 3. Crop to the video frame only

The goal is not just trimming outer whitespace. The final image must show only the visible movie frame.

Remove:

- the YouTube title text at the top
- the black header area
- the play or progress bar
- any thin red seek line at the bottom
- control icons
- popups or notification overlays when possible
- black bars and empty borders

Treat these as failed crops that must be fixed before cleanup:

- title text plus a dark header band still visible at the top
- a dark footer band still visible below the movie frame
- bottom playback controls or the seek bar still visible

### 4. Validation

After writing the files, verify:

- all `1.jpg` to `5.jpg` exist
- `meta-data.json` exists
- the metadata title is correct
- the JPGs open successfully
- the top title/header chrome is gone
- the bottom controls/footer chrome is gone
- no red seek bar remains

### 5. Example Screenshot Pattern

Typical inputs look like paused YouTube screenshots of a full movie, where the raw image may still contain:

- the title bar at the top
- the seek bar and playback controls at the bottom
- watermarks inside the movie frame
- occasional popup overlays in a corner

The crop should remove the YouTube chrome and keep the movie frame itself.

If the first pass fails, recrop from the original `Screenshot ...` files instead of editing the generated JPGs.
Only delete the original `Screenshot ...` files after these checks pass.
