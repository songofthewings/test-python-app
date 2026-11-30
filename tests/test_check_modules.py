import contextlib
import importlib.metadata
import io
import os
import subprocess
import sys
import unittest
from unittest import mock

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, ROOT)

import check_modules  # noqa: E402

SCRIPT = os.path.join(ROOT, "check_modules.py")
MISSING = "no_such_module_xyz_12345"


class FakeDist:
    def __init__(self, name, version):
        self.metadata = {"Name": name}
        self.version = version


def run_main(argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = check_modules.main(argv)
    return code, out.getvalue()


class ListInstalledTest(unittest.TestCase):
    def fake(self, dists):
        return mock.patch("importlib.metadata.distributions", return_value=dists)

    def test_sorted_case_insensitive_deduped_and_skips_nameless(self):
        dists = [
            FakeDist("Zeta", "3"),
            FakeDist("alpha", "1.0"),
            FakeDist("Beta", "2"),
            FakeDist(None, "9"),
            FakeDist("alpha", "0.5"),  # shadowed copy, first one wins
        ]
        with self.fake(dists):
            self.assertEqual(
                check_modules.list_installed(),
                [("alpha", "1.0"), ("Beta", "2"), ("Zeta", "3")],
            )

    def test_main_without_args_prints_name_and_version_in_order(self):
        with self.fake([FakeDist("b", "2"), FakeDist("a", "1.0")]):
            code, out = run_main([])
        self.assertEqual(code, 0)
        self.assertEqual(out.splitlines(), ["a 1.0", "b 2"])

    def test_real_environment_is_sorted(self):
        names = [name.lower() for name, _ in check_modules.list_installed()]
        self.assertEqual(names, sorted(names))


class CheckModulesTest(unittest.TestCase):
    def test_version_is_reported(self):
        with mock.patch("importlib.metadata.version", return_value="1.2.3"):
            self.assertEqual(check_modules.check_modules(["json"])["json"], "1.2.3")

    def test_importable_without_distribution_is_unknown_version(self):
        with mock.patch(
            "importlib.metadata.version",
            side_effect=importlib.metadata.PackageNotFoundError("json"),
        ):
            self.assertEqual(
                check_modules.check_modules(["json"])["json"], "unknown version"
            )

    def test_missing_module_is_none(self):
        self.assertIsNone(check_modules.check_modules([MISSING])[MISSING])

    def test_edge_case_names_are_none_without_raising(self):
        result = check_modules.check_modules(["", MISSING + ".sub"])
        self.assertIsNone(result[""])
        self.assertIsNone(result[MISSING + ".sub"])

    def test_unexpected_error_from_find_spec_counts_as_missing(self):
        with mock.patch("importlib.util.find_spec", side_effect=RuntimeError("boom")):
            self.assertIsNone(check_modules.check_modules(["whatever"])["whatever"])


class MainTest(unittest.TestCase):
    def test_all_installed_exits_zero_with_a_line_per_name(self):
        code, out = run_main(["json", "sys"])
        self.assertEqual(code, 0)
        self.assertNotIn("MISSING", out)
        self.assertIn("json: installed", out)
        self.assertIn("sys: installed", out)

    def test_any_missing_exits_one(self):
        code, out = run_main(["json", MISSING])
        self.assertEqual(code, 1)
        self.assertIn("%s: MISSING" % MISSING, out)
        self.assertIn("json: installed", out)

    def test_main_prints_version_line(self):
        with mock.patch("importlib.metadata.version", return_value="4.5"):
            code, out = run_main(["json"])
        self.assertEqual(code, 0)
        self.assertIn("json: installed (4.5)", out)


def run_main_split(argv):
    """Run main() and return (exit code, stdout, stderr)."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = check_modules.main(argv)
    return code, out.getvalue(), err.getvalue()


class DescriptionTest(unittest.TestCase):
    def test_listing_heading_has_count_and_interpreter_on_stderr(self):
        with mock.patch("importlib.metadata.distributions",
                        return_value=[FakeDist("b", "2"), FakeDist("a", "1.0")]):
            code, out, err = run_main_split([])
        self.assertEqual(code, 0)
        self.assertEqual(out.splitlines(), ["a 1.0", "b 2"])  # stdout unchanged
        self.assertIn("Installed Python distributions (2)", err)
        self.assertIn(sys.executable, err)
        self.assertIn("Python %d.%d" % sys.version_info[:2], err)

    def test_check_heading_and_summary_counts(self):
        code, out, err = run_main_split(["json", "sys", MISSING])
        self.assertEqual(code, 1)
        self.assertIn("Checking 3 module(s)", err)
        self.assertIn(sys.executable, err)
        self.assertIn("2 installed, 1 missing.", err)
        self.assertNotIn("installed,", out)  # summary is not on stdout

    def test_all_installed_summary(self):
        code, _, err = run_main_split(["json"])
        self.assertEqual(code, 0)
        self.assertIn("1 installed, 0 missing.", err)

    def test_unknown_version_note_only_when_it_occurred(self):
        with mock.patch("importlib.metadata.version",
                        side_effect=importlib.metadata.PackageNotFoundError("json")):
            _, _, err = run_main_split(["json"])
        self.assertIn('"unknown version" means', err)
        with mock.patch("importlib.metadata.version", return_value="1.0"):
            _, _, err = run_main_split(["json"])
        self.assertNotIn("unknown version", err)

    def test_duplicate_names_counted_once(self):
        code, out, err = run_main_split(["json", "json"])
        self.assertEqual(code, 0)
        self.assertEqual(len(out.splitlines()), 1)
        self.assertIn("Checking 1 module(s)", err)
        self.assertIn("1 installed, 0 missing.", err)

    def test_all_missing_summary(self):
        code, out, err = run_main_split([MISSING, MISSING + "_2"])
        self.assertEqual(code, 1)
        self.assertIn("Checking 2 module(s)", err)
        self.assertIn("0 installed, 2 missing.", err)

    def test_unknown_version_note_appears_once_for_several_modules(self):
        with mock.patch("importlib.metadata.version",
                        side_effect=importlib.metadata.PackageNotFoundError("x")):
            _, _, err = run_main_split(["json", "sys"])
        self.assertEqual(err.count('"unknown version" means'), 1)

    def test_check_stdout_lines_exact_via_cli(self):
        proc = subprocess.run(
            [sys.executable, SCRIPT, "json", MISSING],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True,
        )
        self.assertEqual(proc.returncode, 1)
        lines = proc.stdout.splitlines()
        self.assertEqual(len(lines), 2)
        self.assertTrue(lines[0].startswith("json: installed ("))
        self.assertEqual(lines[1], "%s: MISSING" % MISSING)
        self.assertIn("1 installed, 1 missing.", proc.stderr)

    def test_listing_stdout_has_only_name_version_lines_via_cli(self):
        proc = subprocess.run(
            [sys.executable, SCRIPT],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True,
        )
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Installed Python distributions", proc.stderr)
        self.assertNotIn("Installed Python distributions", proc.stdout)
        for line in proc.stdout.splitlines():
            self.assertRegex(line, r"^\S+ \S+$")


class CliTest(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, SCRIPT] + list(args),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True,
        )

    def test_missing_name_exits_one(self):
        proc = self.run_cli("json", MISSING)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("%s: MISSING" % MISSING, proc.stdout)

    def test_installed_name_exits_zero(self):
        proc = self.run_cli("json")
        self.assertEqual(proc.returncode, 0)
        self.assertIn("json: installed", proc.stdout)


if __name__ == "__main__":
    unittest.main()
