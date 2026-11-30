from datetime import datetime, timedelta

import matplotlib.pyplot as plt
import streamlit as st

from main import run_pipeline


st.set_page_config(
    page_title="DeepFRi Flux Rope Detection",
    page_icon="🛰️",
    layout="wide"
)

st.title("DeepFRi Flux Rope Detection")

st.caption(
    "Automatic detection and visualization of interplanetary flux ropes "
    "using Wind magnetic-field observations."
)


# -------------------------------------------------
# Input: Start and end time
# -------------------------------------------------

with st.form("detection_form"):

    col1, col2 = st.columns(2)

    with col1:
        start_time = st.datetime_input(
            "Start time (UTC)",
            value=datetime(2023, 12, 16, 0, 0),
            step=timedelta(minutes=1)
        )

    with col2:
        end_time = st.datetime_input(
            "End time (UTC)",
            value=datetime(2023, 12, 16, 1, 0),
            step=timedelta(minutes=1)
        )

    submitted = st.form_submit_button(
        "Run Detection",
        type="primary",
        width="stretch"
    )


# -------------------------------------------------
# Execute research pipeline
# -------------------------------------------------

if submitted:

    if start_time >= end_time:

        st.error("End time must be later than start time.")

    elif end_time - start_time > timedelta(days=7):

        st.error("The selected time interval cannot exceed 7 days.")
    else:

        try:

            with st.spinner("Running DeepFRi detection..."):

                fig = run_pipeline(start_time, end_time)

            st.success("Detection completed!")

            st.subheader("Flux ropes embedded in solar wind data")

            st.pyplot(fig, width="stretch")

            plt.close(fig)

        except Exception as e:

            st.error("Pipeline execution failed.")
            st.exception(e)