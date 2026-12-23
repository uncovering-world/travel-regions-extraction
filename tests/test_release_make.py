"""The order of the steps that build the package."""
import importlib.util
from pathlib import Path

import pytest

MAKE = Path(__file__).resolve().parents[1] / "experiments" / "release-draft" / "make.py"
spec = importlib.util.spec_from_file_location("release_make", MAKE)
make = importlib.util.module_from_spec(spec)
spec.loader.exec_module(make)


def test_going_on_after_a_stop_keeps_the_order_and_ends_with_the_same_step():
    rest = make.groups_from("render_map.py")
    assert rest[0] == ["experiments/release-draft/render_map.py"]
    assert rest == make.STEPS[-len(rest):]


def test_a_script_that_is_no_step_is_refused():
    with pytest.raises(SystemExit):
        make.groups_from("no_such.py")
