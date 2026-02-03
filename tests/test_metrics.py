from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / 'src'))

from opsdash import metrics  # noqa: E402


def test_safe_div():
    assert metrics.safe_div(10, 0) == 0.0
    assert metrics.safe_div(10, 2) == 5.0


def test_performance_clipped():
    value = metrics.performance(60, 100, 1)
    assert value <= 1.2
