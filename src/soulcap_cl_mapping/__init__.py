"""SOULCAP ↔ Cell Ontology mapping utilities."""

import sys
from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("soulcap-cl-mapping")
except PackageNotFoundError:
    __version__ = "unknown"

# A Windows console (cp1252) can't print characters such as "→" used in CLI
# messages and help text; print a stand-in instead of crashing the command.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(errors="backslashreplace")  # type: ignore[union-attr]
    except (AttributeError, ValueError):
        pass
