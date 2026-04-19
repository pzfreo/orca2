import subprocess
import sys
from pathlib import Path

from generate import HEIGHTS_MM, OUT_DIR, SIZE_MM


def test_generate_produces_one_step_per_height(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    subprocess.run([sys.executable, str(Path(__file__).parent / "generate.py")], check=True)

    out = tmp_path / OUT_DIR.name
    produced = sorted(out.glob("*.step"))
    assert len(produced) == len(HEIGHTS_MM)
    for h in HEIGHTS_MM:
        f = out / f"plate_{SIZE_MM:g}x{SIZE_MM:g}x{h:g}mm.step"
        assert f.exists(), f"missing {f.name}"
        assert f.stat().st_size > 0, f"{f.name} is empty"
