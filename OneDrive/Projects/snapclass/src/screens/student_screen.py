import time
from textwrap import dedent
from typing import Any, cast

import numpy as np
from PIL import Image
import streamlit as st

from src.ui.base_layout import (
    style_base_layout,
    style_background_dashboard,
    style_background_student,
)
from src.components.subject_card import subject_card
from src.components.dialog_enroll import enroll_dialog
from src.database.db import (
    get_all_students,
    create_student,
    get_student_subjects,
    get_student_attendance,
    unenroll_student_to_subject,
)


def student_dashboard():

    style_base_layout()
    style_background_dashboard()

    student_data = st.session_state.student_data
    student_id = student_data["student_id"]

    # ==========================================
    # CUSTOM STUDENT DASHBOARD STYLING
    # ==========================================

    st.markdown(dedent("""
        <style>

        .block-container {
        padding-top: 0rem !important;
        margin-top: -3.5rem !important;
    }

    header[data-testid="stHeader"] {
        height: 0rem !important;
        min-height: 0rem !important;
    }

        /* Dashboard Header */
        .student-welcome {
            font-family: 'Outfit', sans-serif;
            font-size: 15px;
            color: #81766D;
            font-weight: 500;
            margin-bottom: 3px;
        }

        .student-name {
            font-family: 'Outfit', sans-serif;
            font-size: 25px;
            font-weight: 800;
            color: #302923;
            margin: 0;
        }

        .dashboard-subtitle {
            color: #81766D;
            font-size: 14px;
            margin-top: 5px;
        }

        .dashboard-label {
            color: #C86D3B;
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 2px;
            text-transform: uppercase;
        }

        /* Section Heading */
        .section-title {
            font-size: 23px;
            font-weight: 800;
            color: #302923;
            margin-bottom: 3px;
        }

        .section-description {
            font-size: 13px;
            color: #81766D;
            margin-top: 0;
        }

        /* Subject Cards */
        div[data-testid="stVerticalBlockBorderWrapper"] {
            border-radius: 14px !important;
        }

        /* Buttons */
        div.stButton > button {
            border-radius: 9px !important;
            min-height: 42px !important;
        }

        /* Dividers */
        hr {
            border-color: #DECFC2 !important;
            margin: 1.2rem 0 !important;
        }

        </style>
    """), unsafe_allow_html=True)


    # ==========================================
    # HEADER
    # ==========================================

    header_left, header_right = st.columns(
        [1.5, 1],
        vertical_alignment="center"
    )

    with header_left:

        st.markdown(
            '<div class="dashboard-label">STUDENT PORTAL</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <div class="teacher-brand">
                                SNAP <span>CLASS.</span>
                            </div>
            """
                , unsafe_allow_html=True)

        st.caption("Smart Attendance Management System")


    with header_right:

        st.markdown(
            f"""
            <div style="text-align: right;">
                <div class="student-welcome">Welcome back,</div>
                <div class="student-name">{student_data["name"]}</div>
                <div class="dashboard-subtitle">
                    Your learning dashboard
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        _, logout_col = st.columns([1.5, 1])

        with logout_col:

            if st.button(
                "Logout",
                key="student_logout_btn",
                type="secondary",
                width="stretch"
            ):

                st.session_state["is_logged_in"] = False
                del st.session_state.student_data
                st.rerun()


    st.divider()


    # ==========================================
    # SUBJECT SECTION HEADER
    # ==========================================

    section_left, section_right = st.columns(
        [1.5, 1],
        vertical_alignment="center"
    )

    with section_left:

        st.markdown(
            """
            <div class="section-title">
                My Subjects
            </div>

            <div class="section-description">
                Manage your enrolled courses and track your attendance.
            </div>
            """,
            unsafe_allow_html=True
        )


    with section_right:

        if st.button(
            "＋  Enroll in Subjects",
            type="primary",
            width="stretch"
        ):
            enroll_dialog()


    st.markdown("<br>", unsafe_allow_html=True)


    # ==========================================
    # FETCH STUDENT DASHBOARD DATA
    # ==========================================

    with st.spinner("Loading your enrolled subjects..."):

        from src.database.db import get_student_dashboard_data

        start_time = time.perf_counter()

        dashboard_data = get_student_dashboard_data(student_id)

        end_time = time.perf_counter()

        print(
            f"Student dashboard database execution: "
            f"{end_time - start_time:.4f} seconds"
        )


    # ==========================================
    # DISPLAY ENROLLED SUBJECTS
    # ==========================================

    if not dashboard_data:

        with st.container(border=True):

            st.markdown(
                "<h3 style='text-align:center;'>No subjects enrolled yet</h3>",
                unsafe_allow_html=True
            )

            st.markdown(
                "<p style='text-align:center;color:#81766D;'>"
                "Start by enrolling in a subject to see your attendance here."
                "</p>",
                unsafe_allow_html=True
            )

            if st.button(
                "Explore Subjects",
                type="primary",
                width="stretch"
            ):
                enroll_dialog()

    else:

        st.markdown(
            f"""
            <div style="
                color: #81766D;
                font-size: 13px;
                margin-bottom: 12px;
            ">
                You are currently enrolled in
                <b style="color:#C86D3B;">
                    {len(dashboard_data)} subjects
                </b>
            </div>
            """,
            unsafe_allow_html=True
        )

        cols = st.columns(2, gap="large")

        for i, sub_node in enumerate(dashboard_data):

            sub = sub_node["subject"]

            sid = sub["subject_id"]
            sub_name = sub["name"]

            stats = {
                "total": sub_node["total"],
                "attended": sub_node["attended"]
            }


            # ==================================
            # UNENROLL BUTTON
            # ==================================

            def unerolled_button(
                course_id=sid,
                course_name=sub_name,
                idx=i
            ):

                if st.button(
                    "Unenroll from this course",
                    key=f"unenroll_{course_id}_{idx}",
                    width="stretch",
                    type="secondary"
                ):

                    unenroll_student_to_subject(
                        student_id,
                        course_id
                    )

                    st.toast(
                        f"Unenrolled from {course_name} successfully!"
                    )

                    st.rerun()


            # ==================================
            # SUBJECT CARD
            # ==================================

            with cols[i % 2]:

                with st.container(border=True):

                    subject_card(
                        name=sub["name"],
                        code=sub["subject_code"],
                        section=sub["section"],
                        stats=[
                            ("", "Total", stats["total"]),
                            ("", "Attended", stats["attended"]),
                        ],
                        footer_callback=unerolled_button
                    )

def student_screen():

    style_base_layout()
    style_background_student()

    if "student_data" in st.session_state:
        student_dashboard()
        return

    st.markdown(dedent("""
        <style>

        .block-container {
            max-width: 1020px !important;
            padding-top: 0.45rem !important;
            padding-bottom: 1.2rem !important;
        }

        .teacher-brand {
            font-size: 2.55rem !important;
            color: #302923 !important;
        }

        .teacher-brand span {
            color: #C86D3B !important;
        }

        .faceid-heading {
            font-family: "Outfit", sans-serif !important;
            color: #302923;
            font-size: 1.85rem;
            font-weight: 800;
            letter-spacing: -0.025em;
            line-height: 1.15;
            text-align: center;
            margin-top: 8px;
            margin-bottom: 8px;
        }

        .camera-label {
            font-family: "Outfit", sans-serif !important;
            color: #81766D;
            font-size: 14px;
            font-weight: 600;
            margin-bottom: 6px;
        }

        [data-testid="stHorizontalBlock"] [data-testid="stHorizontalBlock"] {
            gap: 0 !important;
        }

        [data-testid="stHorizontalBlock"] [data-testid="stHorizontalBlock"] > [data-testid="stColumn"]:last-child {
            display: flex !important;
            justify-content: flex-end !important;
            padding-right: 0 !important;
        }

        [data-testid="stHorizontalBlock"] [data-testid="stHorizontalBlock"] > [data-testid="stColumn"]:last-child div.stButton {
            width: 100% !important;
            display: flex !important;
            justify-content: flex-end !important;
        }

        div.stButton > button {
            min-height: 44px;
            padding: 0.55rem 1.25rem !important;
            font-size: 14.5px !important;
            background-color: #FFFFFF !important;
            color: #302923 !important;
            border: 1px solid #DECFC2 !important;
        }

        div.stButton > button:hover {
            background-color: #F2E5DC !important;
            border-color: #C86D3B !important;
            color: #302923 !important;
        }

        div.stButton > button[data-testid="stBaseButton-primary"] {
            background-color: #C86D3B !important;
            color: #FFFFFF !important;
            border: 1px solid #C86D3B !important;
            font-weight: 700 !important;
        }

        div.stButton > button[data-testid="stBaseButton-primary"]:hover {
            background-color: #AD5930 !important;
            color: #FFFFFF !important;
            border-color: #AD5930 !important;
        }

        [data-testid="stCameraInput"] {
            width: 100% !important;
            max-width: 100% !important;
            padding: 0 !important;
            margin: 0 !important;
            border: none !important;
            background-color: #FAF5F0 !important;
            box-shadow: none !important;
        }

        [data-testid="stCameraInput"] > div {
            width: 100% !important;
            max-width: 100% !important;
            padding: 0 !important;
            margin: 0 !important;
            border: none !important;
            background-color: #FAF5F0 !important;
        }

        [data-testid="stCameraInput"] video,
        [data-testid="stCameraInput"] img {
            width: 100% !important;
            object-fit: cover !important;
            border: none !important;
            border-radius: 12px !important;
        }

        [data-testid="stCameraInput"] button {
            width: 100% !important;
            min-height: 42px !important;
            margin-top: 8px !important;
            background-color: #C86D3B !important;
            color: #FFFFFF !important;
            border: 1px solid #C86D3B !important;
            border-radius: 10px !important;
            font-weight: 700 !important;
            font-size: 14.5px !important;
        }

        [data-testid="stCameraInput"] button:hover {
            background-color: #AD5930 !important;
            color: #FFFFFF !important;
            border-color: #AD5930 !important;
        }

        .faceid-footer {
            text-align: center;
            font-family: "Outfit", sans-serif !important;
            color: #81766D;
            font-size: 12px;
            margin-top: 16px;
        }

        @media (max-width: 768px) {
            .teacher-brand {
                font-size: 2rem !important;
            }

            .faceid-heading {
                font-size: 1.5rem;
                margin-top: 6px;
                margin-bottom: 8px;
            }
        }

        </style>
    """), unsafe_allow_html=True)

    left, center, right = st.columns([0.8, 4.4, 0.8])

    with center:
        logo_col, button_col = st.columns([2, 1.15], vertical_alignment="center")

        with logo_col:
            st.markdown("""
                <div class="teacher-brand">
                    SNAP <span>CLASS.</span>
                </div>
            """, unsafe_allow_html=True)

        with button_col:
            if st.button("← Go back to Home", key="student_go_home", use_container_width=True):
                st.session_state["login_type"] = None
                st.rerun()

        st.markdown("""
            <div class="faceid-heading">
                Login using FaceID
            </div>
        """, unsafe_allow_html=True)

        st.markdown("""
            <div class="camera-label">
                Position your face in the center
            </div>
        """, unsafe_allow_html=True)

        show_registertion = False

        captured_image = st.camera_input(
            "Take Photo",
            key="student_face_camera"
        )

        if captured_image is not None:
            from src.pipelines.face_pipeline import predict_attendance
            image = np.array(Image.open(captured_image))

            with st.spinner("AI is scanning..."):

                detected, all_ids, num_faces = predict_attendance(image)

                if num_faces == 0:
                    st.warning("Face Not Found!")

                elif num_faces > 1:
                    st.warning("Multiple Faces Found!")

                else:
                    if detected:

                        student_id = list(detected.keys())[0]

                        all_students = cast(
                            list[dict[str, Any]],
                            get_all_students()
                        )

                        student = next(
                            (
                                s for s in all_students
                                if s.get("student_id") == student_id
                            ),
                            None
                        )  # type: ignore

                        if student:
                            st.session_state.is_logged_in = True
                            st.session_state.user_role = "student"
                            st.session_state.student_data = student

                            st.toast("Welcome Back!")

                            time.sleep(1)
                            st.rerun()

                    else:
                        st.info("Face Not Recognized. You might be a new student!")
                        show_registertion = True

        if show_registertion:

            st.markdown("---")
            st.header("Register New Profile")

            new_name = st.text_input("Enter your name")

            st.subheader("Optional: Voice Enrollment")
            st.info("Enroll for voice-only attendance")

            audio_data = None

            try:
                audio_data = st.audio_input("Record a short phrase")
            except Exception:
                st.error("Audio recording failed")

            if st.button("Create Account"):

                if new_name:

                    if captured_image is not None:
                        from src.pipelines.face_pipeline import get_face_embeddings, train_classifier

                        with st.spinner("Creating profile..."):

                            img = np.array(Image.open(captured_image))
                            encodings = get_face_embeddings(img)

                            if encodings:

                                face_emb = encodings[0].tolist()
                                voice_emb = None

                                if audio_data:
                                    from src.pipelines.voice_pipeline import get_voice_embedding
                                    voice_emb = get_voice_embedding(audio_data.read())

                                response_data = create_student(
                                    new_name,
                                    face_emb,
                                    voice_emb
                                )

                                if response_data:

                                    train_classifier()

                                    st.session_state.is_logged_in = True
                                    st.session_state.user_role = "student"
                                    st.session_state.student_data = response_data[0]

                                    st.toast(f"Profile Created! Hi {new_name}!")

                                    time.sleep(1)
                                    st.rerun()

                                else:
                                    st.error("Couldn't capture facial features for recognition.")

                    else:
                        st.warning("Please capture your face first.")

                else:
                    st.warning("Please enter your name.")

    st.markdown("""
        <div class="faceid-footer">
            Snap Class · Attendance Management System
        </div>
    """, unsafe_allow_html=True)