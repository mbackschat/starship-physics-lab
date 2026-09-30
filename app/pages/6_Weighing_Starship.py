"""Chapter 6: how to weigh a rocket you have never touched."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import streamlit as st
from components.shell import (
    chapter_footer,
    formula_block,
    library,
    mode,
    page,
    plot_chart,
    reset_button,
    sidebar,
    try_this,
    why,
)

from labbook.casestudy import weigh_from_burn
from labbook.charts import mass_breakdown
from labbook.formula import Formula, Term
from labbook.navigation import ARTICLE_URL
from labbook.palette import Series
from labbook.tables import Col, table
from labbook.units import Quantity

page(
    "6 · Weighing Starship",
    "An observed burn constrains total mass; residual fuel changes the dry-mass inference.",
)
formatter = sidebar()
chart_mode = mode()
lib = library()

st.markdown(
    """
SpaceX has not published Starship's empty weight since 2019. That is awkward,
because as the next chapter shows, it is the number that decides everything.

So it has to be measured from outside. The rocket equation works backwards: if
you know how much propellant a burn used and how much it changed the vehicle's
speed, you can infer its total mass under those assumptions.
"""
)

st.divider()
st.subheader("Flight 13, 24 July 2026")

flight = lib.flight(13)
st.markdown(
    f"""
Thirty-nine minutes after launch, Starship relit a single Raptor and slowed
down. The burn was visible, it was timed, and the speed change was reported.
Those inputs let us work backwards, provided the speed change represents the
engine-produced change in a consistent velocity frame.

*{flight.ship_outcome.strip() if flight.ship_outcome else ""}*
"""
)

controls, result_column = st.columns([1, 1.6], gap="large")

with controls:
    seconds = st.slider(
        "How long the engine ran",
        key="c6.seconds",
        min_value=8.0,
        max_value=20.0,
        value=14.0,
        step=0.5,
        format="%.1f s",
        help="Observed at 14 seconds on Flight 13.",
    )
    thrust = st.slider(
        "Sea-level-equivalent thrust",
        key="c6.thrust",
        min_value=200.0,
        max_value=280.0,
        value=250.0,
        step=5.0,
        format="%.0f tf",
        help=(
            "The article's mass-flow assumption uses thrust on a 327 s sea-level "
            "basis. This is not the engine's actual thrust in vacuum."
        ),
    )
    speed_change = st.slider(
        "How much it slowed down",
        key="c6.slowdown",
        min_value=100.0,
        max_value=180.0,
        value=138.9,
        step=1.0,
        format="%.0f m/s",
        help="Reported as 500 km/h, which is 139 m/s.",
    )
    # Drawn here, filled in once the residual slider below exists: a reset
    # button can only restore a control it has already seen.
    reset_slot = st.container()
    engine_isp = 327.0
    vacuum_isp = 350.0
    propellant = thrust / engine_isp * seconds

with result_column:
    weighing = weigh_from_burn(propellant_t=propellant, delta_v=speed_change, isp=vacuum_isp)
    one, two, three = st.columns(3)
    one.metric("Propellant burnt", formatter.mass(propellant, digits=1))
    two.metric("Inferred post-burn total", formatter.mass(weighing.mass_after_t, digits=0))
    three.metric("Before the burn", formatter.mass(weighing.mass_before_t, digits=0))
    st.markdown(
        f"""
Burning **{formatter.mass(propellant, digits=1)}** of propellant to lose
**{formatter.velocity(speed_change, digits=0)}** implies a total mass of
**{formatter.mass(weighing.mass_after_t, digits=0)}** when the burn finished.

That is an inference from these inputs. Assumed thrust and engine efficiency,
and the interpretation of the reported speed change, affect the answer.
"""
    )

st.caption(
    "Propellant flow follows the article's sea-level-equivalent thrust / 327 s "
    "assumption; the mass inference uses 350 s for the sea-level engine firing in vacuum. "
    "These engine-efficiency inputs are held fixed in this example."
)

st.warning(
    "**This is the total.** Ship plus whatever propellant was still in "
    "the tanks. Splitting that into an empty weight requires assuming how much "
    "was left, and that is where honest people start to disagree.",
    icon="⚠️",
)

residual = st.slider(
    "Assume this much propellant was still aboard",
    key="c6.residual",
    min_value=0.0,
    max_value=300.0,
    value=40.0,
    step=1.0,
    format="%.0f t",
    help="For the landing burn and manoeuvring. Nobody outside SpaceX knows this number.",
)
if residual >= weighing.mass_after_t:
    st.error(
        "The assumed residual propellant uses up the entire inferred mass. "
        "Reduce the residual assumption to leave a positive mass for the vehicle."
    )
else:
    dry = weighing.dry_mass_t(residual)
    st.metric("Implied empty weight", formatter.mass(dry, digits=0))
    formula_block(
        Formula(
            name="Separate the vehicle from what remains in its tanks",
            symbolic="m_dry = m_total − m_residual",
            terms=[
                Term("m_total", weighing.mass_after_t, Quantity.MASS, digits=1),
                Term("m_residual", residual, Quantity.MASS, digits=1),
            ],
            result=Term("m_dry", dry, Quantity.MASS, digits=1),
            note="For this post-deployment example, no cargo is assumed to remain aboard.",
        ),
        formatter,
    )
    plot_chart(
        mass_breakdown(
            ["After the relight"],
            {Series.STRUCTURE: [dry], Series.RECOVERY: [residual]},
            formatter=formatter,
            mode=chart_mode,
            title="The same inferred total, a different split",
            subtitle="Residual propellant is assumed; it need not all be spent on recovery.",
            series_labels={Series.RECOVERY: "Assumed residual propellant"},
        ),
        width="stretch",
    )
    st.markdown(
        table(
            [{"dry": dry, "residual": residual, "total": weighing.mass_after_t}],
            [
                Col("dry", "Implied dry mass", Quantity.MASS, digits=1),
                Col("residual", "Assumed residual", Quantity.MASS, digits=1),
                Col("total", "Inferred post-burn total", Quantity.MASS, digits=1),
            ],
            formatter=formatter,
        )
    )

with reset_slot:
    reset_button("c6.seconds", "c6.thrust", "c6.slowdown", "c6.residual")

st.divider()
st.subheader("Three mass estimates, with different assumptions")

rows = [
    {
        "method": "The 14 s relight on Flight 13",
        "low": weigh_from_burn(propellant_t=10.0, delta_v=138.9, isp=350).mass_after_t,
        "high": weigh_from_burn(propellant_t=10.7, delta_v=138.9, isp=350).mass_after_t,
        "measures": "Total mass before reentry",
    },
    {
        "method": "Article's hover-based landing estimate",
        "low": 200.0,
        "high": 250.0,
        "measures": "Mass at landing",
    },
    {
        "method": "Musk, September 2019",
        "low": 200.0,
        "high": 200.0,
        "measures": "Dry mass of a prototype, without a heat shield",
    },
]
st.markdown(
    table(
        rows,
        [
            Col("method", "How"),
            Col("low", "Lowest", Quantity.MASS, digits=0),
            Col("high", "Highest", Quantity.MASS, digits=0),
            Col("measures", "Which mass it describes"),
        ],
        formatter=formatter,
    )
)

why(
    "How does hovering weigh anything?",
    """
By bracketing it between two thrust limits.

The landing burn is flown on two engines, which together cannot throttle below
roughly 180 tonnes of thrust. If the ship can hover on them without being pushed
back up, it weighs at least that much.

At the other end, a single Raptor at full throttle produces about 250 tonnes of
thrust, and one engine has been enough to hold it briefly. So it weighs less
than that.

These are conditional thrust brackets on **total landing mass**, including
propellant. The article's 200 to 250 tonne range is an assessment; a roughly
180 tonne lower thrust limit does not independently prove a 200 tonne lower
mass bound. Observations at different moments also need not refer to the same
propellant load.
""",
)

try_this(
    "Move the residual slider first: the total stays fixed while the dry mass changes. "
    "Then set the burn to 10 seconds and to 14. The inferred total moves by about "
    "70 tonnes. This is why the exact burn duration matters so much, and why the "
    f"[source article]({ARTICLE_URL}) is careful to give a range rather than a "
    "single number."
)

st.caption(
    "Burn duration can be observed; thrust, engine efficiency and residual propellant "
    "require assumptions. A different residual load can imply a different dry mass "
    "from the same observed burn."
)

chapter_footer(6)
