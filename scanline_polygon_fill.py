"""Visualisasi algoritma Scan Line Polygon Fill.

Tugas Mandiri 5 - Grafika Komputer
Materi: Object Filling

Jalankan:
    python scanline_polygon_fill.py
    python scanline_polygon_fill.py --output hasil_scanline.png --no-show
"""

from __future__ import annotations

import argparse
import math
from fractions import Fraction
from pathlib import Path
from typing import Sequence

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

Point = tuple[int, int]


# Koordinat poligon berdasarkan ilustrasi pada materi.
DEFAULT_POLYGON: tuple[Point, ...] = (
    (10, 0),
    (10, 30),
    (20, 40),
    (30, 30),
    (40, 40),
    (52, 28),
    (52, 20),
    (80, 25),
    (80, 0),
)


def scanline_polygon_fill(vertices: Sequence[Point]) -> list[Point]:
    """Mengembalikan koordinat piksel yang berada di dalam poligon.

    Setiap edge diperlakukan sebagai interval setengah terbuka [y_min, y_max).
    Dengan demikian, vertex pada ujung atas edge tidak dihitung dua kali saat
    sebuah scan line tepat melewati titik sudut poligon.

    Args:
        vertices: Titik sudut poligon berurutan, minimal tiga titik.

    Raises:
        ValueError: Jika poligon memiliki kurang dari tiga titik.
    """
    if len(vertices) < 3:
        raise ValueError("Poligon harus memiliki minimal tiga vertex.")

    y_min = math.ceil(min(y for _, y in vertices))
    y_max = math.floor(max(y for _, y in vertices))
    filled_pixels: list[Point] = []

    for y in range(y_min, y_max + 1):
        intersections: list[float] = []

        for index, first_point in enumerate(vertices):
            second_point = vertices[(index + 1) % len(vertices)]
            x1, y1 = first_point
            x2, y2 = second_point

            if y1 > y2:
                x1, y1, x2, y2 = x2, y2, x1, y1

            # Edge horizontal tidak berkontribusi sebagai titik potong.
            if y1 == y2:
                continue

            # Interval setengah terbuka menangani special case pada vertex.
            if y1 <= y < y2:
                x_intersection = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
                intersections.append(x_intersection)

        intersections.sort()

        for left, right in zip(intersections[0::2], intersections[1::2]):
            # ceil/floor memastikan hanya pusat piksel di dalam pasangan titik
            # potong yang diwarnai.
            for x in range(math.ceil(left), math.floor(right) + 1):
                # Dua rentang dapat bertemu di satu titik sudut cekung.
                if not filled_pixels or filled_pixels[-1] != (x, y):
                    filled_pixels.append((x, y))

    return filled_pixels


def create_visualization(
    vertices: Sequence[Point], filled_pixels: Sequence[Point]
) -> tuple[plt.Figure, plt.Axes]:
    """Membuat visualisasi poligon dan hasil pengisian piksel."""
    closed_polygon = [*vertices, vertices[0]]
    border_x = [x for x, _ in closed_polygon]
    border_y = [y for _, y in closed_polygon]
    fill_x = [x for x, _ in filled_pixels]
    fill_y = [y for _, y in filled_pixels]

    figure, axes = plt.subplots(figsize=(11, 6.5))
    axes.scatter(
        fill_x,
        fill_y,
        color="#facc15",
        edgecolors="none",
        marker="s",
        s=18,
        label=f"Filled Area ({len(filled_pixels)} pixels)",
        zorder=2,
    )
    axes.plot(
        border_x,
        border_y,
        color="#0284c7",
        linewidth=3,
        marker="o",
        markersize=5,
        label="Polygon Border",
        zorder=3,
    )

    axes.set_title(
        "Scan Line Polygon Filling Algorithm",
        fontsize=14,
        fontweight="bold",
        pad=12,
    )
    axes.set_xlabel("Koordinat X")
    axes.set_ylabel("Koordinat Y")
    axes.set_xlim(0, 90)
    axes.set_ylim(-5, 45)
    axes.set_aspect("equal", adjustable="box")
    axes.grid(True, linestyle="--", alpha=0.45)
    axes.legend()
    figure.tight_layout()
    return figure, axes


def intersections_at_y(vertices: Sequence[Point], y: int) -> list[float]:
    """Mengembalikan titik potong poligon dengan scan line pada koordinat y."""
    intersections: list[float] = []

    for index, first_point in enumerate(vertices):
        second_point = vertices[(index + 1) % len(vertices)]
        x1, y1 = first_point
        x2, y2 = second_point

        if y1 > y2:
            x1, y1, x2, y2 = x2, y2, x1, y1

        if y1 == y2:
            continue

        if y1 <= y < y2:
            x_intersection = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
            intersections.append(x_intersection)

    return sorted(intersections)


def create_animation(
    vertices: Sequence[Point], interval: int = 180
) -> tuple[plt.Figure, FuncAnimation]:
    """Membuat animasi pengisian poligon per scan line."""
    closed_polygon = [*vertices, vertices[0]]
    border_x = [x for x, _ in closed_polygon]
    border_y = [y for _, y in closed_polygon]
    y_min = math.ceil(min(y for _, y in vertices))
    y_max = math.floor(max(y for _, y in vertices))
    scan_lines = list(range(y_min, y_max + 1))
    pixels_by_y: dict[int, list[Point]] = {}

    for x, y in scanline_polygon_fill(vertices):
        pixels_by_y.setdefault(y, []).append((x, y))

    figure, axes = plt.subplots(figsize=(11, 6.5))
    axes.plot(
        border_x,
        border_y,
        color="#0284c7",
        linewidth=3,
        marker="o",
        markersize=5,
        label="Polygon Border",
        zorder=3,
    )
    filled_scatter = axes.scatter(
        [],
        [],
        color="#facc15",
        edgecolors="none",
        marker="s",
        s=18,
        label="Filled Area",
        zorder=2,
    )
    intersection_scatter = axes.scatter(
        [],
        [],
        color="#dc2626",
        s=55,
        label="Intersection",
        zorder=5,
    )
    scan_line = axes.axhline(
        y=y_min,
        color="#16a34a",
        linestyle="--",
        linewidth=2,
        label="Active Scan Line",
        zorder=4,
    )
    status_text = axes.text(
        0.02,
        0.96,
        "",
        transform=axes.transAxes,
        va="top",
        fontsize=10,
        bbox={"boxstyle": "round", "facecolor": "white", "alpha": 0.85},
    )

    axes.set_title(
        "Animasi Scan Line Polygon Filling Algorithm",
        fontsize=14,
        fontweight="bold",
        pad=12,
    )
    axes.set_xlabel("Koordinat X")
    axes.set_ylabel("Koordinat Y")
    axes.set_xlim(0, 90)
    axes.set_ylim(-5, 45)
    axes.set_aspect("equal", adjustable="box")
    axes.grid(True, linestyle="--", alpha=0.45)
    axes.legend(loc="upper right")
    figure.tight_layout()

    cumulative_pixels: list[Point] = []
    pixels_until_y: dict[int, list[Point]] = {}
    for y in scan_lines:
        cumulative_pixels.extend(pixels_by_y.get(y, []))
        pixels_until_y[y] = cumulative_pixels.copy()

    def update(frame_index: int) -> tuple:
        y = scan_lines[frame_index]
        filled_pixels = pixels_until_y[y]
        intersections = intersections_at_y(vertices, y)

        filled_scatter.set_offsets(filled_pixels)
        intersection_offsets = [(x, y) for x in intersections]
        intersection_scatter.set_offsets(intersection_offsets or [(math.nan, math.nan)])
        scan_line.set_ydata([y, y])
        status_text.set_text(
            f"Scan line: y = {y}\n"
            f"Intersections: {len(intersections)}\n"
            f"Filled pixels: {len(filled_pixels)}"
        )
        return filled_scatter, intersection_scatter, scan_line, status_text

    animation = FuncAnimation(
        figure,
        update,
        frames=len(scan_lines),
        interval=interval,
        repeat=False,
        blit=False,
    )
    return figure, animation


def parse_args() -> argparse.Namespace:
    """Membaca argumen command line."""
    parser = argparse.ArgumentParser(
        description="Visualisasi algoritma Scan Line Polygon Fill."
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Lokasi file PNG hasil visualisasi, misalnya hasil_scanline.png.",
    )
    parser.add_argument(
        "--no-show",
        action="store_true",
        help="Tidak membuka jendela plot. Cocok untuk menyimpan gambar saja.",
    )
    parser.add_argument(
        "--animate",
        action="store_true",
        help="Menampilkan proses pengisian poligon sebagai animasi.",
    )
    parser.add_argument(
        "--animation-output",
        type=Path,
        help="Lokasi file GIF animasi, misalnya animasi_scanline.gif.",
    )
    parser.add_argument(
        "--interval",
        type=int,
        default=180,
        help="Jeda antar-frame animasi dalam milidetik. Default: 180.",
    )
    args = parser.parse_args()
    if args.interval <= 0:
        parser.error("--interval harus positif")
    if args.animation_output and not 10 <= args.interval <= 655350:
        parser.error("Interval GIF harus antara 10 dan 655350 milidetik")
    return args


def main() -> None:
    """Menjalankan contoh pengisian poligon dari materi."""
    args = parse_args()

    if args.animate or args.animation_output:
        figure, animation = create_animation(DEFAULT_POLYGON, args.interval)

        if args.animation_output:
            # GIF menyimpan durasi setiap frame dalam satuan 10 milidetik.
            duration_ms = ((args.interval + 5) // 10) * 10
            frames_per_second = Fraction(1000, duration_ms)
            animation.save(
                args.animation_output,
                writer=PillowWriter(fps=frames_per_second),
            )
            print(f"Animasi tersimpan di: {args.animation_output.resolve()}")

        if args.no_show:
            plt.close(figure)
        else:
            plt.show()
        return

    filled_pixels = scanline_polygon_fill(DEFAULT_POLYGON)
    figure, _ = create_visualization(DEFAULT_POLYGON, filled_pixels)

    if args.output:
        figure.savefig(args.output, dpi=180, bbox_inches="tight")
        print(f"Visualisasi tersimpan di: {args.output.resolve()}")

    print(f"Jumlah piksel yang diisi: {len(filled_pixels)}")

    if args.no_show:
        plt.close(figure)
    else:
        plt.show()


if __name__ == "__main__":
    main()
