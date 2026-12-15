"""Run Culebra examples with isolated inputs, including a generated light grid."""

from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


def run(year, day, data):
    with TemporaryDirectory() as tmp:
        relative = Path("aoc", str(year), str(day))
        folder = Path(tmp) / relative
        folder.mkdir(parents=True)
        (folder / "input.txt").write_text(data)
        result = subprocess.run(
            [sys.executable, "-m", "culebra.interpreter", ROOT / relative / "sol.culebra"],
            cwd=tmp,
            env={**os.environ, "PYTHONPATH": str(ROOT)},
            text=True,
            capture_output=True,
            check=False,
        )
        if result.returncode:
            raise AssertionError(result.stdout + result.stderr)
        return result.stdout.strip()


class AdventOfCode(unittest.TestCase):
    def test_examples(self):
        for year in (2025, 2026):
            for day in range(1, 13):
                with self.subTest(year=year, day=day):
                    folder = ROOT / "aoc" / str(year) / str(day)
                    data = (folder / "sample.txt").read_text()
                    expected = (folder / "expected.txt").read_text().strip()
                    self.assertEqual(run(year, day, data), expected)
                    print(f"{year}/{day:02} OK", flush=True)

    def test_light_coordinates(self):
        # The small example has no light 2026. Translate the grid so its
        # origin differs from the coordinates given for the three anchors.
        anchors = {(47, 30): 1, (29, 59): 2, (56, 35): 3, (28, 31): 2026}
        grid = {(x, y): anchors.get((x, y), 3000 + 31 * y + x)
                for y in range(30, 61) for x in range(27, 58)}
        wires = []
        for (x, y), light in grid.items():
            neighbors = [str(grid[p]) for p in [(x + 1, y), (x, y + 1)] if p in grid]
            if neighbors:
                wires.append(f"{light}-" + ",".join(neighbors))
        self.assertEqual(run(2026, 6, "\n".join(reversed(wires))), f"{grid[42, 45]}\n28,31")


if __name__ == "__main__":
    unittest.main()
