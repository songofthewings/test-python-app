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

UNKNOWN_VERSION = "unknown version"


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
            result[name] = UNKNOWN_VERSION
    return result


def _describe_interpreter():
    """Return e.g. "/usr/bin/python3 (Python 3.9.6)" for the running interpreter."""
    return "%s (Python %s)" % (sys.executable, ".".join(str(part) for part in sys.version_info[:3]))


def _say(text):
    """Print explanatory text to stderr."""
    print(text, file=sys.stderr)


def main(argv=None):
    """Run the CLI and return the exit code.

    With no names, print all installed distributions and return 0. With names, print
    the status of each and return 1 if any is missing, otherwise 0. argv defaults to
    sys.argv[1:].
    """
    names = sys.argv[1:] if argv is None else list(argv)
    # Descriptive text goes to stderr so the stdout lines stay stable for scripts.
    if not names:
        installed = list_installed()
        _say("Installed Python distributions (%d) in %s:" % (len(installed), _describe_interpreter()))
        for name, version in installed:
            print("%s %s" % (name, version))
        return 0
    results = check_modules(names)  # a dict, so repeated names collapse
    _say("Checking %d module(s) in %s. Names are import names:" % (len(results), _describe_interpreter()))
    for name, version in results.items():
        if version is None:
            print("%s: MISSING" % name)
        else:
            print("%s: installed (%s)" % (name, version))
    missing = sum(1 for version in results.values() if version is None)
    _say("%d installed, %d missing." % (len(results) - missing, missing))
    if UNKNOWN_VERSION in results.values():
        _say('"%s" means the module is importable but has no distribution of that name.' % UNKNOWN_VERSION)
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
