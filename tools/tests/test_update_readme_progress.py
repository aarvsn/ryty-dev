import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import update_readme_progress as updater


def dataset(with_shader_source=True, with_gfx1013=True):
    data = {
        "libraries": {
            "done": 9,
            "total": 20,
            "percent": 45.0,
            "groups": [
                {"name": "libBig", "label": "Big", "done": 6, "todo": 14},
                {"name": "libMid", "label": "Mid", "done": 3, "todo": 1},
                {"name": "libZero", "label": "Zero", "done": 0, "todo": 0},
            ],
        },
    }
    if with_shader_source:
        source = {"instructions": {"total": 10, "decoded": 5, "translated": 5}}
        if with_gfx1013:
            source["profiles"] = {
                "gfx1013": {"instructions": {"total": 4, "decoded": 1}}}
        data["shader_source"] = source
    return data


def readme_with_anchor():
    return ("# Ryty\n\n"
            "[Progress history](https://example.test/history.html) - "
            "[static snapshot](docs/progress/progress.html)\n"
            "\n"
            "<sub>* System libraries footnote.</sub>\n")


class RenderTests(unittest.TestCase):
    def test_global_bars_and_headline(self):
        block = updater.render(dataset(), "2026-01-02")
        self.assertIn("### Live progress - updated 2026-01-02", block)
        self.assertIn("9/20 (45.00%)", block)
        self.assertIn("5/10 (50.00%)", block)
        self.assertIn("1/4 (25.00%)", block)
        self.assertIn("Libraries", block)
        self.assertIn("RDNA2 forms", block)
        self.assertIn("gfx1013 forms", block)

    def test_missing_shader_source_omits_shader_lines(self):
        block = updater.render(dataset(with_shader_source=False), "2026-01-02")
        self.assertIn("Libraries", block)
        self.assertNotIn("RDNA2 forms", block)
        self.assertNotIn("gfx1013 forms", block)

    def test_missing_gfx1013_profile_omits_only_that_line(self):
        block = updater.render(dataset(with_gfx1013=False), "2026-01-02")
        self.assertIn("RDNA2 forms", block)
        self.assertNotIn("gfx1013 forms", block)

    def test_table_sorted_by_declared_total_and_capped(self):
        data = dataset()
        fills = updater.TOP_LIBRARIES - 2
        for index in range(fills):
            data["libraries"]["groups"].append(
                {"name": f"libFill{index:02}", "label": "Fill",
                 "done": 0, "todo": fills - index})
        block = updater.render(data, "2026-01-02")
        rows = [line for line in block.splitlines()
                if line.startswith("| [`lib")]
        self.assertEqual(len(rows), updater.TOP_LIBRARIES)
        totals = [int(row.split("|")[3]) for row in rows]
        self.assertEqual(totals, sorted(totals, reverse=True))
        self.assertIn("| [`libBig`](core/libs/prx/libBig) | 6 | 20 |", block)
        self.assertIn("| [`libMid`](core/libs/prx/libMid) | 3 | 4 |", block)
        self.assertNotIn("libZero", block)

    def test_zero_total_shows_na(self):
        block = updater.render({
            "libraries": {"done": 0, "total": 0, "percent": 0.0,
                          "groups": []},
        }, "2026-01-02")
        self.assertIn("n/a", block)


class UpdateReadmeTests(unittest.TestCase):
    def test_seeds_block_after_history_anchor(self):
        text = readme_with_anchor()
        block = f"{updater.START_MARK}\n### Live progress\n{updater.END_MARK}"
        updated, changed = updater.update_readme(text, block)
        self.assertTrue(changed)
        anchor_end = text.find("\n",
                               text.find(updater.HISTORY_ANCHOR)) + 1
        self.assertTrue(updated.startswith(text[:anchor_end]))
        self.assertIn(updater.START_MARK, updated)
        self.assertIn(updater.END_MARK, updated)
        self.assertTrue(updated.index(updater.START_MARK) <
                        updated.index("<sub>* System libraries"))
        self.assertIn(updater.END_MARK + "\n\n<sub>* System libraries footnote.</sub>",
                      updated)

    def test_replace_between_markers_is_idempotent(self):
        text = readme_with_anchor()
        block = f"{updater.START_MARK}\n### Live progress\n{updater.END_MARK}"
        seeded, _ = updater.update_readme(text, block)
        again, changed = updater.update_readme(seeded, block)
        self.assertFalse(changed)
        self.assertEqual(seeded, again)

    def test_replace_swaps_stale_block(self):
        text = readme_with_anchor()
        stale = f"{updater.START_MARK}\n### Live progress - 2025-12-31\n{updater.END_MARK}"
        seeded, _ = updater.update_readme(text, stale)
        fresh = f"{updater.START_MARK}\n### Live progress - 2026-01-02\n{updater.END_MARK}"
        updated, changed = updater.update_readme(seeded, fresh)
        self.assertTrue(changed)
        self.assertIn("2026-01-02", updated)
        self.assertNotIn("2025-12-31", updated)
        self.assertEqual(updated.count(updater.START_MARK), 1)

    def test_missing_anchor_and_markers_is_an_error(self):
        with self.assertRaises(SystemExit):
            updater.update_readme("# Ryty\n\nNo anchors here.\n", "block")


class MainTests(unittest.TestCase):
    def run_main(self, readme, snapshot):
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            updater.main(["--readme", str(readme),
                          "--progress", str(snapshot),
                          "--date", "2026-01-02"])
        return stdout.getvalue().strip().splitlines()[-1]

    def test_cli_roundtrip(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            readme = root / "README.md"
            readme.write_text(readme_with_anchor(), encoding="utf-8")
            snapshot = root / "progress.json"
            snapshot.write_text(json.dumps(dataset()), encoding="utf-8")

            self.assertEqual(self.run_main(readme, snapshot), "changed")
            first = readme.read_text(encoding="utf-8")
            self.assertIn(updater.START_MARK, first)
            self.assertIn("9/20 (45.00%)", first)
            self.assertIn("updated 2026-01-02", first)

            self.assertEqual(self.run_main(readme, snapshot), "unchanged")
            self.assertEqual(readme.read_text(encoding="utf-8"), first)

    def test_cli_refreshes_stale_date(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            readme = root / "README.md"
            readme.write_text(readme_with_anchor(), encoding="utf-8")
            snapshot = root / "progress.json"
            snapshot.write_text(json.dumps(dataset()), encoding="utf-8")
            self.run_main(readme, snapshot)
            readme.write_text(
                readme.read_text(encoding="utf-8").replace(
                    "updated 2026-01-02", "updated 2025-12-31"),
                encoding="utf-8")
            self.assertEqual(self.run_main(readme, snapshot), "changed")
            self.assertIn("updated 2026-01-02",
                          readme.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
