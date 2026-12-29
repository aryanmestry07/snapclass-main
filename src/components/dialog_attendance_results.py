import streamlit as st
from src.database.db import create_attendance


def show_attendance_result(df, logs):

    st.caption("Review attendance before confirming.")

    # Attendance summary
    present_count = (df["Status"] == "Present").sum()
    absent_count = (df["Status"] == "Absent").sum()

    col1, col2 = st.columns(2)

    with col1:
        st.metric("🟢 Present", present_count)

    with col2:
        st.metric("🔴 Absent", absent_count)

    st.divider()

    st.markdown("**Attendance Details**")

    st.dataframe(
        df,
        hide_index=True,
        width="stretch",
        height=200
    )

    st.divider()

    col1, col2 = st.columns([1, 2])

    with col1:
        if st.button(
            "Discard",
            icon="🗑️",
            width="stretch",
            type="secondary"
        ):
            st.session_state.attendance_images = []
            st.session_state.voice_attendance_results = None
            st.rerun()

    with col2:
        if st.button(
            "Confirm & Save",
            icon="✅",
            width="stretch",
            type="primary"
        ):
            try:
                create_attendance(logs)

                st.toast("Attendance saved successfully!")

                st.session_state.attendance_images = []
                st.session_state.voice_attendance_results = None

                st.rerun()

            except Exception as e:
                st.error(f"Sync failed: {str(e)}")


@st.dialog("Attendance Review", width="medium")
def attendance_result_dialog(df, logs):
    show_attendance_result(df, logs)