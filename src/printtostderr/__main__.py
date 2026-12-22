"""Run printtostderr as a module."""

__all__: list[str] = []

import sys

from printtostderr import main

if __name__ == "__main__":
    sys.exit(main())
