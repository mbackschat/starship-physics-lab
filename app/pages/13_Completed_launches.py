"""Completed launch examples connect evidence to the lab's experiments."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import streamlit as st
from components.shell import chapter_footer, chapter_link, library, page, reset_button, sidebar, why

from labbook.launches import load_examples
from labbook.navigation import REPOSITORY_URL
from labbook.sharing import collect, read_choice
from labbook.tables import Col, table

page("13 · Completed launches", "A completed launch answers some questions and leaves others open.")
formatter = sidebar()
lib = library()
examples = load_examples(lib)
by_key = {example.key: example for example in examples}

if "c13.launch" not in st.session_state:
    st.session_state["c13.launch"] = read_choice(
        collect(st.session_state, st.query_params),
        "launch",
        default=examples[0].key,
        allowed=by_key,
    )

picked = st.selectbox(
    "Completed launch",
    options=list(by_key),
    format_func=lambda key: by_key[key].name,
    key="c13.launch",
    help="Separate a completed flight's outcome from capability claims and missing data.",
)
reset_button("c13.launch")
if st.query_params.get("launch") != picked:
    st.query_params["launch"] = picked
example = by_key[picked]

st.subheader(example.name)
st.caption(
    f"Source-local launch date: {example.launch_date(lib)} · Evidence checked {example.reviewed}"
)
cargo = example.delivered_cargo(lib)
st.markdown(f"**Observed outcome**\n\n{example.observed}")
st.markdown(example.cargo_description(lib))
if cargo is None:
    st.caption("Cargo mass unpublished")
else:
    st.metric("Documented delivered cargo mass", formatter.mass(cargo))
st.markdown(
    f"**Vehicle variant:** {example.variant}\n\n"
    f"**Destination:** {example.destination_frame(lib)}\n\n"
    f"**Recovery outcome:** {example.recovery_outcome(lib)}"
)

why("Operator capability claims", example.claimed)
if example.capacity_claims:
    with st.expander("Advertised capacities and their reference frames"):
        st.markdown(
            table(
                [
                    {
                        "capacity": claim.mass_label(formatter),
                        "orbit": claim.destination,
                        "recovery": claim.recovery,
                        "variant": claim.variant,
                        "source": f"[Claim source]({claim.source})",
                    }
                    for claim in example.capacity_claims
                ],
                [
                    Col("capacity", "Claimed capacity"),
                    Col("orbit", "Claim reference orbit"),
                    Col("recovery", "Claim recovery mode"),
                    Col("variant", "Claim variant"),
                    Col("source", "Source"),
                ],
            )
        )
        st.caption("These capability claims are not measurements of this flight's cargo.")
why("Estimates and inference limits", example.estimated)
st.info(f"**Still unknown:** {example.unknown}")

st.markdown("**Explore the related physics**")
chapter_link(example.experiment_chapter)
chapter_link(6)
st.markdown(
    f"[Source record and qualifications]({REPOSITORY_URL}/blob/main/{example.knowledge_path})"
)
for index, source in enumerate(example.sources, start=1):
    st.markdown(f"[Evidence source {index}]({source})")
st.caption(
    "These are dated examples. Orbital delivery, recovered hardware and flight of the same "
    "hardware again are separate observations. A test load does not measure maximum capacity."
)

chapter_footer(13)
