#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Iterable

from PIL import Image


IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp"}


def percentile(values: list[float], pct: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    if len(ordered) == 1:
        return ordered[0]
    rank = max(0.0, min(1.0, pct / 100.0)) * (len(ordered) - 1)
    low = int(rank)
    high = min(low + 1, len(ordered) - 1)
    fraction = rank - low
    return ordered[low] * (1.0 - fraction) + ordered[high] * fraction


def sample_positions(start: int, stop: int, target_points: int = 180) -> list[int]:
    length = max(0, stop - start)
    if length == 0:
        return []
    step = max(1, length // target_points)
    positions = list(range(start, stop, step))
    if positions[-1] != stop - 1:
        positions.append(stop - 1)
    return positions


def scan_rows(image: Image.Image, left: int, top: int, right: int, bottom: int) -> tuple[list[float], list[float], list[float]]:
    pixels = image.load()
    xs = sample_positions(left, right)
    energies: list[float] = []
    brightnesses: list[float] = []
    red_ratios: list[float] = []

    for y in range(top, bottom):
        previous = None
        diff_sum = 0.0
        brightness_sum = 0.0
        red_count = 0

        for x in xs:
            r, g, b = pixels[x, y]
            brightness_sum += (0.299 * r) + (0.587 * g) + (0.114 * b)
            if r >= 150 and r >= g + 35 and r >= b + 35:
                red_count += 1
            if previous is not None:
                pr, pg, pb = previous
                diff_sum += abs(r - pr) + abs(g - pg) + abs(b - pb)
            previous = (r, g, b)

        denom = max(1, len(xs) - 1)
        energies.append(diff_sum / denom)
        brightnesses.append(brightness_sum / len(xs))
        red_ratios.append(red_count / len(xs))

    return energies, brightnesses, red_ratios


def scan_cols(image: Image.Image, left: int, top: int, right: int, bottom: int) -> tuple[list[float], list[float]]:
    pixels = image.load()
    ys = sample_positions(top, bottom)
    energies: list[float] = []
    brightnesses: list[float] = []

    for x in range(left, right):
        previous = None
        diff_sum = 0.0
        brightness_sum = 0.0

        for y in ys:
            r, g, b = pixels[x, y]
            brightness_sum += (0.299 * r) + (0.587 * g) + (0.114 * b)
            if previous is not None:
                pr, pg, pb = previous
                diff_sum += abs(r - pr) + abs(g - pg) + abs(b - pb)
            previous = (r, g, b)

        denom = max(1, len(ys) - 1)
        energies.append(diff_sum / denom)
        brightnesses.append(brightness_sum / len(ys))

    return energies, brightnesses


def smooth(values: Iterable[float], radius: int = 3) -> list[float]:
    data = list(values)
    smoothed: list[float] = []
    for index in range(len(data)):
        start = max(0, index - radius)
        end = min(len(data), index + radius + 1)
        window = data[start:end]
        smoothed.append(sum(window) / len(window))
    return smoothed


def find_band(energies: list[float], brightnesses: list[float], min_run: int) -> tuple[int, int]:
    energy_smooth = smooth(energies)
    brightness_smooth = smooth(brightnesses)

    energy_threshold = max(18.0, percentile(energy_smooth, 70) * 0.52)
    brightness_threshold = max(12.0, percentile(brightness_smooth, 30) * 0.55)

    mask = [
        energy >= energy_threshold
        or (brightness >= brightness_threshold and energy >= energy_threshold * 0.45)
        for energy, brightness in zip(energy_smooth, brightness_smooth)
    ]

    start = 0
    while start < len(mask):
        if all(mask[start : min(len(mask), start + min_run)]):
            break
        start += 1

    end = len(mask) - 1
    while end >= 0:
        run_start = max(0, end - min_run + 1)
        if all(mask[run_start : end + 1]):
            break
        end -= 1

    if start >= end:
        return 0, len(mask)

    while start < end and energy_smooth[start] < energy_threshold * 0.55 and brightness_smooth[start] < brightness_threshold * 1.1:
        start += 1

    while end > start and energy_smooth[end] < energy_threshold * 0.55 and brightness_smooth[end] < brightness_threshold * 1.1:
        end -= 1

    return start, end + 1


def fallback_box(width: int, height: int) -> tuple[int, int, int, int]:
    left = int(width * 0.03)
    right = width - int(width * 0.03)
    top = int(height * 0.09)
    bottom = height - int(height * 0.14)
    return left, top, right, bottom


def trim_red_seek_bar(
    image: Image.Image,
    left: int,
    top: int,
    right: int,
    bottom: int,
) -> int:
    probe_height = min(100, max(20, (bottom - top) // 4))
    probe_top = max(top, bottom - probe_height)
    energies, brightnesses, red_ratios = scan_rows(image, left, probe_top, right, bottom)

    for offset in range(len(red_ratios) - 1, -1, -1):
        if red_ratios[offset] >= 0.12 and brightnesses[offset] >= 35:
            return max(top + 1, probe_top + offset - 2)

    return bottom


def detect_crop_box(image: Image.Image) -> tuple[int, int, int, int]:
    rgb = image.convert("RGB")
    width, height = rgb.size

    row_start, row_end = find_band(*scan_rows(rgb, 0, 0, width, height)[:2], min_run=max(6, height // 140))
    top = row_start
    bottom = row_end

    if bottom - top < int(height * 0.45):
        return fallback_box(width, height)

    bottom = trim_red_seek_bar(rgb, 0, top, width, bottom)

    col_start, col_end = find_band(*scan_cols(rgb, 0, top, width, bottom), min_run=max(6, width // 180))
    left = col_start
    right = col_end

    if right - left < int(width * 0.55) or bottom - top < int(height * 0.45):
        return fallback_box(width, height)

    left = max(0, left)
    top = max(0, top)
    right = min(width, right)
    bottom = min(height, bottom)

    return left, top, right, bottom


def list_source_images(folder: Path) -> list[Path]:
    all_images = [
        path
        for path in folder.iterdir()
        if path.is_file() and path.suffix.lower() in IMAGE_SUFFIXES
    ]

    screenshot_images = sorted(
        [path for path in all_images if path.name.startswith("Screenshot")],
        key=lambda path: path.name.lower(),
    )
    if screenshot_images:
        return screenshot_images

    reserved_names = {f"{index}.jpg" for index in range(1, 6)}
    return sorted(
        [
            path
            for path in all_images
            if path.name.lower() not in reserved_names
        ],
        key=lambda path: path.name.lower(),
    )


def write_metadata(folder: Path, movie_name: str) -> None:
    payload = {
        "movie": movie_name,
        "contributor": "",
        "twitterId": "",
    }
    metadata_path = folder / "meta-data.json"
    metadata_path.write_text(f"{json.dumps(payload, indent=4)}\n", encoding="utf-8")


def validate_outputs(folder: Path) -> None:
    for index in range(1, 6):
        path = folder / f"{index}.jpg"
        if not path.exists():
            raise RuntimeError(f"Missing output file: {path.name}")
        with Image.open(path) as image:
            image.verify()

    metadata_path = folder / "meta-data.json"
    if not metadata_path.exists():
        raise RuntimeError("Missing output file: meta-data.json")


def process_folder(folder: Path, movie_name: str, keep_originals: bool) -> None:
    if not folder.exists():
        raise FileNotFoundError(f"Folder does not exist: {folder}")
    if not folder.is_dir():
        raise NotADirectoryError(f"Path is not a directory: {folder}")

    source_images = list_source_images(folder)
    if len(source_images) != 5:
        names = ", ".join(path.name for path in source_images) or "none"
        raise RuntimeError(
            "Expected exactly 5 source images, found "
            f"{len(source_images)}: {names}"
        )

    written_files: list[str] = []

    for index, source_path in enumerate(source_images, start=1):
        output_path = folder / f"{index}.jpg"
        with Image.open(source_path) as image:
            crop_box = detect_crop_box(image)
            cropped = image.convert("RGB").crop(crop_box)
            cropped.save(output_path, format="JPEG", quality=95, optimize=True)
        written_files.append(output_path.name)

    write_metadata(folder, movie_name)
    validate_outputs(folder)

    if not keep_originals:
        for source_path in source_images:
            source_path.unlink()

    print(f"Processed folder: {folder}")
    print(f"Created files: {', '.join(written_files)}, meta-data.json")
    if keep_originals:
        print("Original screenshots kept.")
    else:
        print("Original screenshots deleted after validation.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Convert 5 local screenshots into 1.jpg to 5.jpg and meta-data.json."
    )
    parser.add_argument(
        "--folder",
        required=True,
        type=Path,
        help="Folder containing the 5 local screenshots.",
    )
    parser.add_argument(
        "--movie",
        required=True,
        help="Movie title to store in meta-data.json.",
    )
    parser.add_argument(
        "--keep-originals",
        action="store_true",
        help="Keep the original source screenshots after the outputs are validated.",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    try:
        process_folder(
            folder=args.folder.expanduser().resolve(),
            movie_name=args.movie,
            keep_originals=args.keep_originals,
        )
    except Exception as exc:  # noqa: BLE001
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
