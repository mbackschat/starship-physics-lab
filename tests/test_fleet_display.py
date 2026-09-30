"""The overview and selected vehicle must use the reader's same units."""

from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from labbook.units import UnitSystem

APP = Path(__file__).resolve().parents[1] / "app"


@pytest.mark.parametrize("expanded", [False, True])
def test_fleet_table_and_detail_use_the_same_selected_units(expanded):
    app = AppTest.from_file(str(APP / "Home.py"), default_timeout=60)
    app.switch_page("pages/12_Fleet.py").run()
    app.radio(key="unit_system").set_value(UnitSystem.US)
    app.toggle(key="c12.columns").set_value(expanded).run()
    assert not app.exception
    overview = next(
        item.value for item in app.markdown
        if item.value.startswith("|") and "Claimed capacity" in item.value
    )
    assert "Claimed capacity (lb)" in overview.splitlines()[0]
    claimed = next(item.value for item in app.metric if item.label == "Simulation cargo (claim)")
    assert claimed.removesuffix(" lb") in overview.splitlines()[2]
