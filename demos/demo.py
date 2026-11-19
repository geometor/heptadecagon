"""Construct and compare all three exact symbolic heptadecagon (17-gon) models."""

from __future__ import annotations

from geometor.heptadecagon import __version__, run_report


def main() -> int:
    """Run the 3-method heptadecagon symbolic report and SVG export.

    Returns:
        Exit status code ``0`` on success.
    """
    print(f"geometor.heptadecagon v{__version__}")
    run_report()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
