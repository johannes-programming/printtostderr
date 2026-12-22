"""Run the printtostderr test suite."""

from __future__ import annotations

__all__: list[str] = ["main"]

import sys

from printtostderr.tests import test


def main() -> int:
    """Return zero if all tests pass and one otherwise."""
    return int(not test().wasSuccessful())


if __name__ == "__main__":
    sys.exit(main())
