"""Local, non-diagnostic Streamlit interface for aggregate mental-health pattern analysis.

Uploaded data is processed in memory by this app; it is not written to disk.
Run locally and do not upload identifiable or restricted participant data.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

st.set_page_config(
    page_title="Mental Health Pattern Discovery",
    page_icon="🧩",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
      .block-container {padding-top: 2rem; max-width: 1440px;}
      [data-testid="stMetric"] {background: #f4f7fb; padding: 16px; border-radius: 12px;}
      .notice {padding: 14px 16px; border-left: 4px solid #5276a7;
               background: #f3f6fa; border-radius: 8px; margin-bottom: 16px;}
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Mental Health Pattern Discovery")
st.caption("Research workspace · Aggregate analysis · Exploratory, non-diagnostic")

st.markdown(
    '<div class="notice"><b>Research-use notice:</b> This dashboard does not diagnose, '
    'screen, predict an individual’s mental-health condition, or recommend treatment. '
    'Clusters and associations are descriptive and do not establish causation.</div>',
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("Dataset")
    uploaded = st.file_uploader("Upload a local CSV file", type=["csv"])
    st.caption("Data is processed in this running session. The app does not save uploads.")
    st.divider()
    st.subheader("Analysis controls")
    run_clustering = st.checkbox("Run exploratory clustering", value=False)
    run_associations = st.checkbox("Run association mining", value=False)
    k_values = st.multiselect("Candidate cluster counts", [2, 3, 4, 5, 6], default=[2, 3, 4])
    min_support = st.slider("Minimum itemset support", 0.01, 0.30, 0.05, 0.01)
    min_confidence = st.slider("Minimum rule confidence", 0.10, 1.00, 0.50, 0.05)

if uploaded is None:
    st.info("Upload the approved, de-identified CSV dataset to begin.")
    st.subheader("What this workspace provides")
    c1, c2, c3 = st.columns(3)
    c1.markdown("**01 · Data quality**\n\nRows, columns, missingness, duplicates and schema checks.")
    c2.markdown("**02 · Exploratory analysis**\n\nOrdinal item distributions and aggregate descriptive summaries.")
    c3.markdown("**03 · Pattern discovery**\n\nOptional clustering and association-rule experiments.")
    st.stop()

try:
    frame = pd.read_csv(uploaded, low_memory=False)
except Exception as exc:
    st.error(f"Could not read this CSV: {exc}")
    st.stop()

st.subheader("Dataset overview")
a, b, c, d = st.columns(4)
a.metric("Records", f"{len(frame):,}")
b.metric("Variables", f"{frame.shape[1]:,}")
c.metric("Duplicate rows", f"{int(frame.duplicated().sum()):,}")
d.metric("Missing cells", f"{int(frame.isna().sum().sum()):,}")

with st.expander("Aggregate column-quality report", expanded=False):
    quality = pd.DataFrame({
        "Variable": frame.columns.astype(str),
        "Data type": [str(frame[col].dtype) for col in frame.columns],
        "Missing": [int(frame[col].isna().sum()) for col in frame.columns],
        "Missing (%)": [round(float(frame[col].isna().mean() * 100), 2) for col in frame.columns],
        "Unique values": [int(frame[col].nunique(dropna=True)) for col in frame.columns],
    })
    st.dataframe(quality, use_container_width=True, hide_index=True)

from src.analysis.clustering import REVISED_ITEMS, run_experiment
from src.analysis.association_mining import ITEMS as ASSOCIATION_ITEMS, run as run_association
from src.analysis.exploratory_analysis import ITEMS as EDA_ITEMS, summarize

required_eda = set(EDA_ITEMS + [
    "DASS_D", "DASS_A", "DASS_S", "DASS_total",
    "PWB_sel", "PWB_pos", "PWB_aut", "PWB_env", "PWB_pur", "PWB_per",
    "sexo_bio", "id_genero", "edad", "study_level", "facultad",
])
missing_eda = sorted(required_eda - set(frame.columns))

if not missing_eda:
    try:
        summary = summarize(frame)
        st.subheader("Exploratory item analysis")
        means = pd.DataFrame([
            {"Item": item, "Mean ordinal response": values["mean_ordinal"],
             "Missing": values["missing"]}
            for item, values in summary["item_summaries"].items()
        ])
        left, right = st.columns([1.5, 1])
        with left:
            fig = px.bar(means, x="Item", y="Mean ordinal response",
                         title="Mean response by questionnaire item")
            fig.update_layout(xaxis_title="", yaxis_range=[0, 4])
            st.plotly_chart(fig, use_container_width=True)
        with right:
            outcome = pd.DataFrame([
                {"Measure": key, "Mean": value["mean"], "Median": value["median"]}
                for key, value in summary["outcome_summaries"].items()
            ])
            st.markdown("**Aggregate outcome summaries**")
            st.dataframe(outcome.round(2), use_container_width=True, hide_index=True)
        st.caption("Ordinal means are descriptive only. Confirm item direction and instrument scoring from official documentation.")
    except Exception as exc:
        st.warning(f"EDA could not be completed: {exc}")
else:
    st.warning(
        "The uploaded file does not contain the complete schema for the repository's "
        "USSQ EDA module. Available columns are still included in the quality report. "
        f"Missing required fields: {', '.join(missing_eda[:12])}"
        + (" …" if len(missing_eda) > 12 else "")
    )

st.divider()
st.subheader("Pattern discovery experiments")

if run_clustering:
    if not k_values:
        st.warning("Select at least one candidate k value.")
    elif not set(REVISED_ITEMS).issubset(frame.columns):
        st.error("Clustering requires the 27 retained EU questionnaire item columns.")
    else:
        with st.spinner("Running exploratory clustering…"):
            try:
                result = run_experiment(frame, k_values, hierarchical_n=min(1500, len(frame)))
                kmeans = pd.DataFrame(result["kmeans"])
                st.markdown("**K-Means comparison**")
                st.dataframe(kmeans.round(4), use_container_width=True, hide_index=True)
                if result["hierarchical_ordinal_distance"]:
                    st.markdown("**Ordinal-distance hierarchical comparison**")
                    st.dataframe(pd.DataFrame(result["hierarchical_ordinal_distance"]).round(4),
                                 use_container_width=True, hide_index=True)
                st.caption("Metrics are internal exploratory diagnostics, not proof of natural groups. DASS/PWB are excluded from clustering features.")
            except Exception as exc:
                st.error(f"Clustering failed validation: {exc}")

if run_associations:
    if not set(ASSOCIATION_ITEMS).issubset(frame.columns):
        st.error("Association mining requires the 27 retained EU questionnaire item columns.")
    else:
        with st.spinner("Mining frequent response combinations…"):
            try:
                result = run_association(frame, min_support=min_support,
                                         min_confidence=min_confidence, max_len=3)
                if result["algorithm_count_mismatches"]:
                    st.error("Apriori and FP-Growth counts do not match. Treat this run as invalid.")
                    st.dataframe(pd.DataFrame(result["algorithm_count_mismatches"]),
                                 use_container_width=True, hide_index=True)
                else:
                    st.success("Apriori and FP-Growth frequent-itemset counts agree.")
                rules = pd.DataFrame(result["association_rules"])
                st.markdown("**Association rules**")
                if rules.empty:
                    st.info("No rules met the selected thresholds.")
                else:
                    st.dataframe(rules.round(4), use_container_width=True, hide_index=True)
                st.caption("Support, confidence, lift and adjusted p-values describe co-occurrence only; they are not causal or clinical evidence.")
            except Exception as exc:
                st.error(f"Association mining failed validation: {exc}")

st.divider()
st.caption("Mental Health Pattern Discovery · Run locally · Do not upload identifiable or restricted data.")
