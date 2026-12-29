import pandas as pd
import streamlit as st

from src.database.config import supabase
from src.pipelines.voice_pipeline import process_bulk_audio
from src.components.dialog_attendance_results import show_attendance_result

from datetime import datetime
from typing import Any, cast


@st.dialog("Voice Attendance", width="medium")
def voice_attendance_dialog(selected_subject_id):

    st.caption(
        "Record classroom audio and let AI identify students by their voices."
    )

    st.markdown("**🎤 Record Classroom Audio**")

    audio_data = st.audio_input("Record or upload audio")

    st.divider()

    if st.button(
        "Analyze Audio",
        icon="🔍",
        width="stretch",
        type="primary"
    ):

        if audio_data is None:
            st.warning("Please record audio first.")
            return

        with st.spinner("Processing classroom audio..."):

            enrolled_res = supabase.table('subject_students').select(
                "*, students(*)"
            ).eq(
                'subject_id', selected_subject_id
            ).execute()

            enrolled_students = cast(
                list[dict[str, Any]],
                enrolled_res.data or []
            )

            if not enrolled_students:
                st.warning("No students enrolled in the course.")
                return

            # Prepare student voice embeddings
            candidates_dict = {
                s['students']['student_id']: s['students']['voice_embedding']
                for s in enrolled_students
                if s.get('students')
                and s['students'].get('voice_embedding')
            }

            if not candidates_dict:
                st.error(
                    "No enrolled students have registered voice profiles."
                )
                return

            # Process recorded audio
            audio_bytes = audio_data.getvalue()

            detected_scores = process_bulk_audio(
                audio_bytes,
                candidates_dict
            )

            results = []
            attendance_to_log = []

            current_timestamp = datetime.now().strftime(
                "%Y-%m-%dT%H:%M:%S"
            )

            # Process attendance results
            for node in enrolled_students:

                student = node.get('students')

                if not student:
                    continue

                student_id = student['student_id']

                ispresent = student_id in detected_scores

                results.append({
                    "Name": student['name'],
                    "ID": student_id,
                    "Source": "Voice Recognition" if ispresent else "-",
                    "Status": "Present" if ispresent else "Absent"
                })

                attendance_to_log.append({
                    'student_id': student_id,
                    'subject_id': selected_subject_id,
                    'timestamp': current_timestamp,
                    'ispresent': bool(ispresent)
                })

            # Store results
            st.session_state.voice_attendance_results = (
                pd.DataFrame(results),
                attendance_to_log
            )

    # Display attendance results
    if st.session_state.get('voice_attendance_results'):

        st.divider()

        df_results, logs = st.session_state.voice_attendance_results

        show_attendance_result(df_results, logs)