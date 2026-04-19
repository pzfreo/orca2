from pathlib import Path

import cadquery as cq

SIZE_MM = 20.0
HEIGHTS_MM = [4.5, 5.0, 5.5, 6.0]
OUT_DIR = Path("build")


def main() -> None:
    OUT_DIR.mkdir(exist_ok=True)
    for h in HEIGHTS_MM:
        plate = cq.Workplane("XY").box(SIZE_MM, SIZE_MM, h, centered=(True, True, False))
        stem = f"plate_{SIZE_MM:g}x{SIZE_MM:g}x{h:g}mm"
        cq.exporters.export(plate, str(OUT_DIR / f"{stem}.stl"))
        cq.exporters.export(plate, str(OUT_DIR / f"{stem}.step"))
        print(f"wrote {stem}.stl and {stem}.step")


if __name__ == "__main__":
    main()
