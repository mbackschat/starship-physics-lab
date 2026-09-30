"""Page furniture shared by every chapter: the sidebar, badges, formula blocks.

Streamlit glue only. Anything with logic in it belongs in :mod:`labbook` so it
can be tested without a browser.
"""

from collections.abc import Sequence

import plotly.graph_objects as go
import streamlit as st

from labbook.catalog import Group, browse, describe_provenance
from labbook.charts import for_page
from labbook.formula import Formula
from labbook.logo import mark
from labbook.navigation import (
    CHAPTERS,
    REPOSITORY_URL,
    Chapter,
    chapter,
    page_files,
    sections,
)
from labbook.palette import Mode
from labbook.units import METRIC, US, Formatter, UnitSystem
from labbook.visuals import table_style
from rocketry.library import Library, load
from rocketry.limits import limit_for
from rocketry.models import Provenance, Vehicle

TITLE = "Starship Physics Lab"
SLOGAN = "Understand Starship. Then build a better one."

# Where `reset_button` remembers what each control was showing the first time it
# drew the page. Namespaced away from the chapter keys so that no reset can
# match it by prefix and try to restore the record of the starting values.
_STARTING_VALUES = "_shell.starting_values"

# The reset button's own key. One per page, so a fixed name is enough, and it
# gives the tests something exact to click.
RESET_KEY = "_shell.reset"


def page(title: str, teaser: str, *, icon: str = "🚀") -> None:
    """Start a chapter: page config, title and the one-line promise.

    Every chapter opens by saying what the reader will learn. No preamble.

    Args:
        title: Chapter title.
        teaser: One sentence saying what this page teaches.
        icon: Browser tab icon.
    """
    st.set_page_config(page_title=f"{title} · {TITLE}", page_icon=icon, layout="wide")
    st.markdown(table_style(), unsafe_allow_html=True)
    st.title(title)
    st.markdown(f"##### {teaser}")


@st.cache_resource
def library() -> Library:
    """The rocket library, loaded once per session.

    Returns:
        The library.
    """
    return load()


def sidebar() -> Formatter:
    """Draw the sidebar and return the reader's chosen unit system.

    Args:
        None.

    Returns:
        The formatter every number on the page should go through.
    """
    with st.sidebar:
        badge, wordmark = st.columns([1, 3], vertical_alignment="center")
        with badge:
            st.markdown(mark(mode=mode(), height=52, uid="side"), unsafe_allow_html=True)
        with wordmark:
            st.markdown(f"### {TITLE}")
        st.caption(SLOGAN)
        st.page_link("Home.py", label="The tour", icon=":material/home:")
        _chapter_nav()
        st.link_button(
            "Source on GitHub",
            REPOSITORY_URL,
            icon=":material/code:",
            width="stretch",
        )
        st.caption("Sources and calculations you can inspect.")
        st.divider()
        choice = st.radio(
            "Units",
            options=[UnitSystem.METRIC, UnitSystem.US],
            format_func=lambda system: system.label,
            key="unit_system",
            help=(
                "Changes how numbers are displayed only. The physics underneath "
                "is always metric, so switching can never change an answer."
            ),
        )
        st.caption(
            "Specific impulse stays in seconds either way. It is the same number "
            "in both systems, which is exactly why engineers quote it."
        )
        st.divider()
    return METRIC if choice is UnitSystem.METRIC else US


def reset_button(*keys: str, label: str = "Reset the controls") -> None:
    """Put this page's controls back where they started.

    A reader who has moved four sliders to see what happens has no way back
    short of reloading, which also throws away the chapter they were on. That
    makes people cautious with the controls, which is the opposite of the point.

    **Restoring means assigning, never deleting**, and the difference is
    invisible to every test that does not open a browser. Clearing a key does
    give the widget its declared default again on the Python side, but
    Streamlit only pushes a value down to the browser when session state was
    *assigned* to. After a delete the slider in front of the reader keeps its
    old position and hands that stale value straight back on the next rerun:
    the page contradicts itself for one run, and then the reset is undone.

    Assigning needs a value, and the starting value cannot be declared here
    because it is not always a constant. A sandbox slider starts at whatever
    the chosen vehicle happens to weigh. So it is remembered the first time
    this function sees the control, which is why **a reset button must be drawn
    after every control it names**. Where the button belongs higher up the
    page, reserve its place with ``st.container()`` and fill it in once the
    controls below exist. ``tests/test_app.py`` holds every page to this.

    Args:
        *keys: The ``key=`` of every control to restore. A widget with no key
            cannot be reset, which is why they all have one. Each is also
            treated as a prefix, so a control whose key varies with another
            control is covered too.
        label: Button text.
    """
    started: dict[str, object] = st.session_state.setdefault(_STARTING_VALUES, {})
    for name in _controls(keys):
        started.setdefault(name, st.session_state[name])

    def restore() -> None:
        for name in _controls(keys):
            if name in started:
                st.session_state[name] = started[name]
            else:
                # A control whose key varies with another control, met for the
                # first time after this button was drawn. It leaves the page
                # entirely once the control above it is restored, so the
                # browser drops it rather than holding a stale value.
                del st.session_state[name]

    st.button(
        label,
        on_click=restore,
        key=RESET_KEY,
        type="tertiary",
        icon=":material/restart_alt:",
        help="Put every control on this page back to the value it started at.",
    )


def _controls(keys: tuple[str, ...]) -> list[str]:
    """Every control a reset covers: the keys named, and any derived from one.

    Args:
        keys: The keys the reset button was given.

    Returns:
        Matching names currently in session state.
    """
    return [
        name
        for name in st.session_state
        if any(name == key or name.startswith(f"{key}_") for key in keys)
    ]


def _chapter_nav() -> None:
    """List every chapter in the sidebar, in order, with none hidden.

    Drawn by hand rather than left to Streamlit, for two reasons. Streamlit's
    own navigation collapses past ten entries behind a "View N more" toggle, so
    the last chapters were invisible to a reader who never clicked it. And it is
    always rendered above anything a page writes, which put the project mark
    underneath its own table of contents.

    `.streamlit/config.toml` turns the built-in one off. Both halves are needed:
    without the config there would be two navigations, without this there would
    be none.
    """
    for section, chapters in sections():
        st.caption(f"**{section.label}**")
        for entry in chapters:
            st.page_link(entry.page_file, label=entry.label)


def chapter_pages() -> list[str]:
    """Every chapter page, as Streamlit refers to them, in chapter order.

    Delegated to :mod:`labbook.navigation`, which is the one place the tour is
    described. Globbing the directory instead would sort 10 and 11 ahead of 2,
    and would let the landing page's list drift away from the files on disk.

    Returns:
        Page paths relative to the entrypoint, in chapter order.
    """
    return page_files()


def chapter_link(number: int, *, question: bool = False) -> None:
    """A link to another chapter, for prose that refers to one.

    Chapters used to cite each other in plain text, which left the reader to
    find them by hand.

    Args:
        number: Which chapter to point at.
        question: Show the chapter's question rather than its title.
    """
    entry = chapter(number)
    st.page_link(
        entry.page_file,
        label=entry.question if question else entry.label,
        icon=":material/arrow_forward:",
    )


def chapter_footer(number: int) -> None:
    """Move the reader on, which is what makes a set of pages a tour.

    Args:
        number: The chapter currently being read.
    """
    entry = chapter(number)
    st.divider()
    back, forward = st.columns(2)
    with back:
        if entry.number > CHAPTERS[0].number:
            previous = chapter(entry.number - 1)
            st.caption("Previous")
            st.page_link(
                previous.page_file,
                label=previous.label,
                icon=":material/arrow_back:",
            )
    with forward:
        if entry.number < CHAPTERS[-1].number:
            following = chapter(entry.number + 1)
            st.caption("Next")
            st.page_link(
                following.page_file,
                label=following.label,
                icon=":material/arrow_forward:",
            )


def chapter_card(entry: Chapter) -> None:
    """One chapter on the landing page, as something the reader can click.

    Args:
        entry: The chapter to offer.
    """
    with st.container(border=True):
        st.page_link(entry.page_file, label=f"**{entry.label}**", icon=":material/play_arrow:")
        st.caption(entry.question if not entry.tag else f"{entry.question} · :grey[{entry.tag}]")


def mode() -> Mode:
    """Chart surface matching the theme the reader is actually looking at.

    Asked of the browser, not of the configuration. `theme.base` is a server
    setting and says nothing about the reader: a browser set to dark takes
    Streamlit's own chrome dark without touching that option, which left every
    chart drawn in light colours and pasted onto a dark page. `st.context.theme`
    reports what the page actually rendered as.

    It is unset for a moment while a theme is changing, and the configured base
    is the right answer to fall back on there.

    Returns:
        Light or dark.
    """
    seen = st.context.theme.type or st.get_option("theme.base")
    return Mode.DARK if seen == "dark" else Mode.LIGHT


def provenance_badge(provenance: Provenance, *, inline: bool = False) -> None:
    """Show how much weight a number can bear.

    Never let a contested estimate look like a measurement. This is the whole
    reason the library tracks provenance.

    Args:
        provenance: Where the number came from.
        inline: Render as a caption rather than a full callout.
    """
    wording = describe_provenance(provenance)
    if inline:
        st.caption(f"**{wording.badge}** · {wording.explanation}")
    elif wording.trustworthy:
        st.success(f"**{wording.badge}** · {wording.explanation}", icon="✅")
    elif provenance is Provenance.CONTESTED:
        st.warning(f"**{wording.badge}** · {wording.explanation}", icon="⚠️")
    else:
        st.info(f"**{wording.badge}** · {wording.explanation}", icon="ℹ️")


def modelling_note(vehicle: Vehicle) -> None:
    """Say what this model cannot represent about a vehicle, before it answers.

    The counterpart to :func:`provenance_badge`. That one says how much weight a
    *number* can bear; this says how much weight the *model that produced it* can
    bear. A reader is owed both, and the direction of the error most of all: a
    payload that comes out high for a vehicle whose boosters really burn
    alongside its core is the expected result, not a discovery.

    Silent for a vehicle the model represents as it flies, which is most of them.

    Args:
        vehicle: The vehicle about to be shown.
    """
    for limit in vehicle.modelling_limits:
        described = limit_for(limit)
        st.info(
            f"**{described.label}.** {described.explanation}\n\n{described.direction}",
            icon="🧮",
        )


def formula_block(formula: Formula, formatter: Formatter) -> None:
    """Show an equation in symbols and again with the reader's numbers in it.

    Args:
        formula: The equation.
        formatter: Unit system to display in.
    """
    st.markdown(f"**{formula.name}**")
    st.code(formula.symbolic, language=None)
    st.code(formula.substituted(formatter), language=None)
    if formula.note:
        st.caption(formula.note)


def plot_chart(figure: go.Figure, *, width: str = "stretch") -> None:
    """Keep chart explanations readable as the page narrows."""
    title, explanation, drawing = for_page(figure)
    with st.container():
        if title:
            st.markdown(f"**{title}**")
        if explanation:
            st.caption(explanation)
        st.plotly_chart(drawing, width=width)


def why(question: str, answer: str) -> None:
    """A collapsed explanation for readers who want the depth.

    Progressive disclosure: the surface stays uncluttered, the reasoning is
    always one click away.

    Args:
        question: The question a curious reader would ask.
        answer: The answer, in markdown.
    """
    with st.expander(f"Why? {question}"):
        st.markdown(answer)


def try_this(suggestion: str) -> None:
    """Nudge the reader towards the interaction that teaches the point.

    Args:
        suggestion: What to try, in markdown.
    """
    st.info(f"**Try this.** {suggestion}", icon="🔬")


def vehicle_picker(
    label: str = "Rocket",
    *,
    default: str = "starship_v3",
    key: str = "vehicle",
    groups: Sequence[Group] | None = None,
) -> str:
    """Choose a vehicle, with the article's rockets offered first.

    A beginner should never face an empty form, so this always has a selection.

    Args:
        label: Widget label.
        default: Vehicle key to start on.
        key: Streamlit widget key.
        groups: Override the grouping, for pages that need a subset.

    Returns:
        The chosen vehicle key.
    """
    lib = library()
    all_groups = list(groups) if groups is not None else browse(lib)
    options: list[str] = []
    captions: dict[str, str] = {}
    for group in all_groups:
        for vehicle_key in group.keys:
            options.append(vehicle_key)
            captions[vehicle_key] = group.name

    def render(vehicle_key: str) -> str:
        vehicle = lib.vehicle(vehicle_key)
        marker = "★ " if vehicle.in_article else ""
        return f"{marker}{vehicle.name}"

    index = options.index(default) if default in options else 0
    chosen = st.selectbox(
        label,
        options,
        index=index,
        format_func=render,
        key=key,
        help=(
            "Every rocket in the library, grouped so the ones the source article "
            "discusses come first. A ★ marks those. Thought experiments never "
            "flew and are kept apart from vehicles that did."
        ),
    )
    st.caption(f"{captions[chosen]} · ★ marks rockets the source article analyses")
    return chosen
