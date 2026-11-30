#!/usr/bin/env python3
"""Check which Python modules are installed in the running interpreter.

Usage:
  python3 check_modules.py            list every installed distribution with its version
  python3 check_modules.py NAME ...   report whether each named module is installed;
                                      exit code 1 if any is missing, otherwise 0
"""
import importlib.metadata
import importlib.util
import sys


def list_installed():
    """Return a sorted list of (name, version) for installed distributions."""
    found = {}
    for dist in importlib.metadata.distributions():
        name = dist.metadata["Name"]
        if name and name not in found:  # first match wins, like importlib.metadata.version
            found[name] = dist.version
    return sorted(found.items(), key=lambda item: item[0].lower())


def _find_spec(name):
    try:
        return importlib.util.find_spec(name)
    except Exception:  # a parent package of a dotted name may fail in any way on import
        return None


def check_modules(names):
    """Return {name: version or "unknown version" or None}. None means not installed.

    Names are import names (e.g. "yaml", not "PyYAML"). A dotted name imports its
    parent package. "unknown version" means importable but no distribution of that name.
    """
    result = {}
    for name in names:
        if _find_spec(name) is None:
            result[name] = None
            continue
        try:
            result[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            result[name] = "unknown version"
    return result


def main(argv=None):
    """Run the CLI and return the exit code.

    With no names, print all installed distributions and return 0. With names, print
    the status of each and return 1 if any is missing, otherwise 0. argv defaults to
    sys.argv[1:].
    """
    names = sys.argv[1:] if argv is None else list(argv)
    if not names:
        for name, version in list_installed():
            print("%s %s" % (name, version))
        return 0
    missing = False
    for name, version in check_modules(names).items():
        if version is None:
            missing = True
            print("%s: MISSING" % name)
        else:
            print("%s: installed (%s)" % (name, version))
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
