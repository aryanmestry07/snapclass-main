import streamlit as st
from src.database.db import create_subjects


@st.dialog("Create New Subject", width="small")
def create_subject_dialog(teacher_id):

    st.markdown("""
        <div style="
            color: #777B85;
            font-size: 14px;
            margin-bottom: 18px;
        ">
            Add a new subject to your teaching dashboard.
        </div>
    """, unsafe_allow_html=True)

    sub_code = st.text_input(
        "Subject Code",
        placeholder="e.g. CS101",
    )

    sub_name = st.text_input(
        "Subject Name",
        placeholder="e.g. Introduction to Computer Science",
    )

    sub_section = st.text_input(
        "Subject Section",
        placeholder="e.g. A",
    )

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button(
        "Create Subject",
        type="primary",
        width="stretch"
    ):

        if sub_code and sub_name and sub_section:
            try:
                create_subjects(
                    sub_code,
                    sub_name,
                    sub_section,
                    teacher_id
                )

                st.toast("Subject created successfully!")
                st.rerun()

            except Exception as e:
                st.error(f"Error: {str(e)}")

        else:
            st.warning("Please fill in all the details.")