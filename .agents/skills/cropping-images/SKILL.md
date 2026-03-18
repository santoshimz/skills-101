---
name: cropping-images
description: Converts 5 local screenshots in a folder into cropped `1.jpg` to `5.jpg` plus `meta-data.json`, then deletes the original `Screenshot ...` files after validation. Use when the user wants screenshots cropped to the visible video frame and renamed into the dataset format.
---

# Cropping Images

## Purpose

Use this skill when the user already has 5 local screenshots in a folder and wants them turned into:

- `1.jpg`
- `2.jpg`
- `3.jpg`
- `4.jpg`
- `5.jpg`
- `meta-data.json`

This package includes a reusable Python CLI at `cropping_images.py`.

## Expected Input

The user will usually provide:

- A folder path
- 5 screenshot files already present in that folder
- The movie name to write into `meta-data.json`

Example:

- Folder: `ppc/1396`
- Movie: `Sardaar Gabbar Singh`

## How To Invoke

The easiest way to invoke this skill is with a plain-English request that includes:

- The target folder
- The movie name
- The instruction to convert the screenshots into dataset format

Standard request style:

```text
I kept 5 screenshots in `ppc/1402`. Use movie name `Jalsa` and convert them to 1.jpg to 5.jpg with meta-data.json.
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

### 1. Inspect The Folder

1. Confirm the target folder exists.
2. Confirm there are exactly 5 source screenshot files.
3. Prefer original files whose names start with `Screenshot`.

### 2. Convert Screenshots

Run:

```bash
python3 cropping_images.py --folder ppc/1396 --movie "Sardaar Gabbar Singh"
```

This will:

- Crop each source image to the visible video frame
- Convert outputs to RGB JPG
- Save them as `1.jpg` to `5.jpg`
- Create `meta-data.json`
- Delete the original source screenshots after validation

To keep the source screenshots:

```bash
python3 cropping_images.py --folder ppc/1396 --movie "Sardaar Gabbar Singh" --keep-originals
```

### 3. Crop To The Video Frame Only

The goal is to keep only the visible movie frame.

Remove:

- The YouTube title text at the top
- The black header area
- The play or progress bar
- Any thin red seek line at the bottom
- Control icons
- Popups or notification overlays when possible
- Black bars and empty borders

Treat these as failed crops that must be fixed before cleanup:

- Title text plus a dark header band still visible at the top
- A dark footer band still visible below the movie frame
- Bottom playback controls or the seek bar still visible

### 4. Validation

After writing the files, verify:

- All `1.jpg` to `5.jpg` exist
- `meta-data.json` exists
- The metadata title is correct
- The JPGs open successfully
- The top title and header chrome are gone
- The bottom controls and footer chrome are gone
- No red seek bar remains
