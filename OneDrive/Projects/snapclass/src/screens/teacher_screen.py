from datetime import datetime
import time
from typing import Any, cast

import numpy as np
import pandas as pd
import streamlit as st

from src.components.dialog_add_photo import add_photos_dialog
from src.components.dialog_attendance_results import attendance_result_dialog
from src.components.dialog_create_subject import create_subject_dialog
from src.components.dialog_share_subject import share_subject_dialog
from src.components.subject_card import subject_card
from src.database.config import supabase
from src.database.db import (
    check_teacher_exists,
    create_teacher,
    get_attendance_for_teacher,
    get_teacher_subject,
    teacher_login,
)
from src.ui.teacher_auth_style import style_teacher_auth


def teacher_screen():

    style_teacher_auth()

    # If teacher is logged in, show dashboard
    if "teacher_data" in st.session_state:
        teacher_dashboard()
        return

    # Always open Login when entering the Teacher Portal
    if st.session_state.get("login_type") == "teacher":
        if st.session_state.get("teacher_auth_mode") is None:
            st.session_state.teacher_auth_mode = "login"

    if "teacher_auth_mode" not in st.session_state:
        st.session_state.teacher_auth_mode = "login"

    # ==============================
    # HEADER
    # ==============================

    col1, col2 = st.columns([2, 1], vertical_alignment="center")

    with col1:
        st.html("""
            <div class="teacher-brand">
                SNAP <span>CLASS.</span>
            </div>
        """)

    with col2:
        st.markdown("<div class='tertiary-btn'>", unsafe_allow_html=True)
        if st.button("← Back to Home", width="stretch", type="tertiary"):
            st.session_state.login_type = None
            st.session_state.teacher_auth_mode = None
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    st.write("")

    # ==============================
    # AUTHENTICATION SECTION
    # ==============================

    mode = st.session_state.teacher_auth_mode

    # ------------------------------
    # LOGIN
    # ------------------------------

    if mode == "login":

        with st.container(border=True):
            st.html("""
                <div class="auth-heading">
                    Welcome Back!
                </div>
                <div class="auth-subheading">
                    Login to manage your classes and attendance.
                </div>
            """)

            teacher_username = st.text_input(
                "Username",
                placeholder="Enter your username",
                key="teacher_login_username"
            )

            teacher_password = st.text_input(
                "Password",
                placeholder="Enter your password",
                type="password",
                key="teacher_login_password"
            )

            st.write("")

            col1, col2 = st.columns(2, gap="medium")

            with col1:
                if st.button(
                    "Login →",
                    width="stretch",
                    type="primary"
                ):

                    if login_teacher(teacher_username, teacher_password):
                        st.toast("Welcome back!")
                        st.rerun()

                    else:
                        st.error("Invalid username or password!")

            with col2:
                if st.button(
                    "Register Instead",
                    width="stretch",
                    type="secondary"
                ):
                    st.session_state.teacher_auth_mode = "register"
                    st.rerun()

    # ------------------------------
    # REGISTER
    # ------------------------------

    else:

        with st.container(border=True):
            st.html("""
                <div class="auth-heading">
                    Create Your Teacher Account
                </div>
                <div class="auth-subheading">
                    Join Snap Class and manage your classroom attendance.
                </div>
            """)

            teacher_username = st.text_input(
                "Username",
                placeholder="Enter your username",
                key="teacher_register_username"
            )

            teacher_name = st.text_input(
                "Full Name",
                placeholder="Enter your full name",
                key="teacher_register_name"
            )

            teacher_password = st.text_input(
                "Password",
                placeholder="Create a password",
                type="password",
                key="teacher_register_password"
            )

            teacher_confirm_password = st.text_input(
                "Confirm Password",
                placeholder="Re-enter your password",
                type="password",
                key="teacher_register_confirm"
            )

            st.write("")

            col1, col2 = st.columns(2, gap="medium")

            with col1:
                if st.button(
                    "Create Account →",
                    width="stretch",
                    type="primary"
                ):

                    success, message = register_teacher(
                        teacher_username,
                        teacher_name,
                        teacher_password,
                        teacher_confirm_password
                    )

                    if success:
                        st.success(message)
                        st.session_state.teacher_auth_mode = "login"
                        st.rerun()

                    else:
                        st.error(message)

            with col2:
                if st.button(
                    "Back to Login",
                    width="stretch",
                    type="secondary"
                ):
                    st.session_state.teacher_auth_mode = "login"
                    st.rerun()

    # ==============================
    # FOOTER
    # ==============================

    st.html("""
        <div class="auth-footer">
            Snap Class · Smart Attendance Management System
        </div>
    """)


# ==================================
# REGISTER TEACHER
# ==================================

def register_teacher(
    teacher_username,
    teacher_name,
    teacher_password,
    teacher_confirm_password
):

    if not teacher_name or not teacher_username or not teacher_password:
        return False, "All Fields are required !!"

    if check_teacher_exists(teacher_username):
        return False, "Username Already Taken !!"

    if teacher_password != teacher_confirm_password:
        return False, "Confirm Password doesn't match !!"

    try:
        create_teacher(
            teacher_username,
            teacher_password,
            teacher_name
        )

        return True, "Successfully Created !! Login Now !"

    except:
        return False, "Unexpected Error !!"


# ==================================
# LOGIN TEACHER
# ==================================

def login_teacher(teacher_username, teacher_password):

    if not teacher_username or not teacher_password:
        return False

    teacher = teacher_login(
        teacher_username,
        teacher_password
    )

    if teacher:
        st.session_state.user_role = "teacher"
        st.session_state.teacher_data = teacher
        st.session_state.is_logged_in = True

        return True

    return False


def teacher_dashboard():

    teacher_data = st.session_state.teacher_data

    if "current_teacher_tab" not in st.session_state:
        st.session_state.current_teacher_tab = "take_attendance"

       # HEADER - BORDERLESS
    with st.container():

        col1, col2 = st.columns(
            [1.5, 1],
            vertical_alignment="center"
        )

        with col1:
            st.html("""
                <div class="teacher-brand">
                    SNAP <span>CLASS.</span>
                </div>
            """)

        with col2:

            welcome_col, logout_col = st.columns(
                [2, 1],
                vertical_alignment="center",
                gap="small"
            )

            with welcome_col:
                st.html(f"""
                    <div style="
                        text-align: right;
                        display: flex;
                        flex-direction: column;
                        justify-content: center;
                        height: 100%;
                    ">
                        <div style="
                            font-size: 11px;
                            color: #81766D;
                            font-weight: 700;
                            letter-spacing: 0.08em;
                        ">
                            TEACHER WORKSPACE
                        </div>

                        <div style="
                            font-size: 16px;
                            font-weight: 700;
                            color: #302923;
                        ">
                            Welcome, {teacher_data['name']}!
                        </div>
                    </div>
                """)

            with logout_col:
                if st.button(
                    "Logout",
                    width="stretch",
                    type="secondary"
                ):
                    st.session_state["is_logged_in"] = False
                    del st.session_state.teacher_data
                    st.session_state.current_teacher_tab = "take_attendance"
                    st.rerun()

    st.write("")

    # NAVIGATION
    st.markdown(
        "<div class='dashboard-nav-label'>WORKSPACE</div>",
        unsafe_allow_html=True
    )

    tab1, tab2, tab3 = st.columns(3, gap="medium")

    tabs = [
        (tab1, "take_attendance", "📸", "Take Attendance"),
        (tab2, "manage_subjects", "📚", "Manage Subjects"),
        (tab3, "attendance_records", "📊", "Attendance Records")
    ]

    for column, tab_key, icon, label in tabs:
        with column:
            if st.button(
                f"{icon}  {label}",
                key=f"nav_{tab_key}",
                width="stretch",
                type=(
                    "primary"
                    if st.session_state.current_teacher_tab == tab_key
                    else "secondary"
                )
            ):
                st.session_state.current_teacher_tab = tab_key
                st.rerun()

    st.write("")

    # DASHBOARD CONTENT

    start_time = time.perf_counter()
    if st.session_state.current_teacher_tab == "take_attendance":
        teacher_tab_take_attendance()

    elif st.session_state.current_teacher_tab == "manage_subjects":
        teacher_tab_take_manage_subjects()

    elif st.session_state.current_teacher_tab == "attendance_records":
        teacher_tab_attendance_records()

    end_time = time.perf_counter()
    print(
        f"Tab: {st.session_state.current_teacher_tab} | "
        f"Execution time: {end_time - start_time:.4f} seconds"
    )


def teacher_tab_take_attendance():
    db_start = time.perf_counter()

    teacher_id = st.session_state.teacher_data['teacher_id']

    if 'attendance_images' not in st.session_state:
        st.session_state.attendance_images = []

    st.html("""
        <div style="margin-top: 4px; margin-bottom: 18px;">
            <div style="
                font-size: 27px;
                font-weight: 700;
                color: #302923;
                letter-spacing: -0.025em;
            ">
                Take Attendance
            </div>
            <div style="
                font-size: 13.5px;
                color: #81766D;
                margin-top: 4px;
            ">
                Capture classroom photos or use voice recognition
                to record student attendance.
            </div>
        </div>
    """)

    subjects = get_teacher_subject(teacher_id)
    db_end = time.perf_counter()

    print(f"Subject database request: {db_end - db_start:.4f} seconds")

    if not subjects:
        st.warning(
            'You havent created any subjects yet! Please create one to begin!'
        )
        return

    subject_options = {
        f"{s['name']} - {s['subject_code']}": s['subject_id']
        for s in subjects
    }

    with st.container(border=True):

        st.markdown(
            "**📚 Classroom Selection**"
        )

        col1, col2 = st.columns(
            [3, 1],
            vertical_alignment="bottom",
            gap="medium"
        )

        with col1:
            selected_subject_label = st.selectbox(
                "Select Subject",
                options=list(subject_options.keys())
            )

        with col2:
            if st.button(
                "📸 Add Photos",
                width="stretch",
                type="secondary"
            ):
                add_photos_dialog()

    selected_subject_id = subject_options[selected_subject_label]

    photo_count = len(st.session_state.attendance_images)

    st.write("")

    gallery_col1, gallery_col2 = st.columns(
        [2, 1],
        vertical_alignment="center"
    )

    with gallery_col1:
        st.markdown("**Classroom Photos**")

    with gallery_col2:
        st.markdown(
            f"""
            <div style="
                text-align: right;
                color: #81766D;
                font-size: 12.5px;
                padding-top: 4px;
            ">
                {photo_count} photo(s) added
            </div>
            """,
            unsafe_allow_html=True
        )

    if photo_count:

        with st.container():

            gallery_cols = st.columns(4, gap="medium")

            for idx, img in enumerate(
                st.session_state.attendance_images
            ):

                with gallery_cols[idx % 4]:
                    st.image(
                        img,
                        width="stretch",
                        caption=f"Photo {idx + 1}"
                    )

    else:

        st.html("""
            <div style="
                background: #F2E5DC;
                border: 1px dashed #DECFC2;
                border-radius: 12px;
                padding: 27px 15px;
                text-align: center;
                margin-bottom: 14px;
            ">
                <div style="font-size: 27px;">📷</div>
                <div style="
                    color: #302923;
                    font-size: 14px;
                    font-weight: 600;
                    margin-top: 8px;
                ">
                    No classroom photos yet
                </div>
                <div style="
                    color: #81766D;
                    font-size: 12.5px;
                    margin-top: 4px;
                ">
                    Add photos to begin face recognition attendance.
                </div>
            </div>
        """)

    st.write("")

    has_photos = bool(st.session_state.attendance_images)

    st.markdown("**Attendance Actions**")

    c1, c2, c3 = st.columns(3, gap="medium")

    with c1:
        if st.button(
            "🗑️ Clear Photos",
            width="stretch",
            type="secondary",
            disabled=not has_photos
        ):
            st.session_state.attendance_images = []
            st.rerun()

    with c2:
        if st.button(
            "🔍 Run Face Analysis",
            width="stretch",
            type="primary",
            disabled=not has_photos
        ):

            with st.spinner(
                'Deep Scanning classroom photos....'
            ):

                all_detected_ids = {}

                for idx, img in enumerate(
                    st.session_state.attendance_images
                ):
                    from src.pipelines.face_pipeline import predict_attendance
                    img_np = np.array(img.convert('RGB'))

                    detected, _, _ = predict_attendance(img_np)

                    if detected:
                        for sid in detected.keys():

                            student_id = int(sid)

                            all_detected_ids.setdefault(
                                student_id, []
                            ).append(f"Photo {idx + 1}")

                enrolled_res = supabase.table(
                    'subject_students'
                ).select(
                    "*,students(*)"
                ).eq(
                    'subject_id', selected_subject_id
                ).execute()

                enrolled_students = cast(
                    list[dict[str, Any]],
                    enrolled_res.data or []
                )

                if not enrolled_students:

                    st.warning(
                        'No students enrolled in this course'
                    )

                else:

                    results = []
                    attendance_to_log = []

                    current_timestamp = datetime.now().strftime(
                        "%Y-%m-%dT%H:%M:%S"
                    )

                    for node in enrolled_students:

                        student = node.get('students')

                        if not student:
                            continue

                        sources = all_detected_ids.get(
                            int(student['student_id']), []
                        )

                        ispresent = len(sources) > 0

                        results.append({
                            "Name": student['name'],
                            "ID": student['student_id'],
                            "Source": ", ".join(sources) if ispresent else "-",
                            "Status": "Present" if ispresent else "Absent"
                        })

                        attendance_to_log.append({
                            'student_id': student['student_id'],
                            'subject_id': selected_subject_id,
                            'timestamp': current_timestamp,
                            'ispresent': bool(ispresent)
                        })

                    if results:
                        attendance_result_dialog(
                            pd.DataFrame(results),
                            attendance_to_log
                        )

    with c3:
        if st.button(
            "🎤 Voice Attendance",
            width="stretch",
            type="secondary"
        ):
            from src.components.dialog_voice_attendance import voice_attendance_dialog
            voice_attendance_dialog(selected_subject_id)


def teacher_tab_take_manage_subjects():
    db_start = time.perf_counter()

    teacher_id = st.session_state.teacher_data['teacher_id']

    header_col, button_col = st.columns(
        [2, 1],
        vertical_alignment="center"
    )

    with header_col:
        st.html("""
            <div style="padding: 4px 0;">
                <div style="
                    font-size: 26px;
                    font-weight: 700;
                    color: #302923;
                    letter-spacing: -0.025em;
                ">
                    Manage Subjects
                </div>
                <div style="
                    font-size: 13.5px;
                    color: #81766D;
                    margin-top: 4px;
                ">
                    Create, organize and share your classroom subjects.
                </div>
            </div>
        """)

    with button_col:
        if st.button(
            "Create Subject",
            width="stretch",
            type="primary"
        ):
            create_subject_dialog(teacher_id)

    st.write("")

    subjects = get_teacher_subject(teacher_id)
    db_end = time.perf_counter()

    print(f"Manage subjects DB request: {db_end - db_start:.4f} seconds")

    if subjects:

        st.markdown(
            f"""
            <div style="
                font-size: 12px;
                font-weight: 700;
                letter-spacing: 0.08em;
                color: #81766D;
                margin-bottom: 12px;
            ">
                YOUR SUBJECTS &nbsp;·&nbsp; {len(subjects)} SUBJECT(S)
            </div>
            """,
            unsafe_allow_html=True
        )

        for idx, sub in enumerate(subjects):

            stats = [
                ("👥", "Students", sub['total_students']),
                ("📚", "Classes", sub['total_classes'])
            ]

            def share_btn(sub_item=sub, row_idx=idx):

                if st.button(
                    "🔗 Share Subject",
                    key=f"share_{sub_item['subject_code']}_{row_idx}",
                    width="stretch",
                    type="secondary"
                ):

                    st.session_state.share_subject_data = {
                        "name": sub_item['name'],
                        "code": sub_item['subject_code']
                    }

                    st.rerun()

            st.markdown("<div class='borderless-subject-card'>", unsafe_allow_html=True)
            with st.container():
                subject_card(
                    name=sub['name'],
                    code=sub['subject_code'],
                    section=sub['section'],
                    stats=stats,
                    footer_callback=share_btn
                )
            st.markdown("</div>", unsafe_allow_html=True)

        share_data = st.session_state.get("share_subject_data")

        if share_data:
            share_subject_dialog(
                share_data['name'],
                share_data['code']
            )

    else:

        st.html("""
            <div style="
                background: #F2E5DC;
                border: 1px dashed #DECFC2;
                border-radius: 14px;
                padding: 35px 20px;
                text-align: center;
                margin-top: 10px;
            ">
                <div style="font-size: 32px;">📚</div>

                <div style="
                    font-size: 16px;
                    font-weight: 700;
                    color: #302923;
                    margin-top: 10px;
                ">
                    No subjects created yet
                </div>

                <div style="
                    font-size: 13px;
                    color: #81766D;
                    margin-top: 6px;
                ">
                    Create your first subject to start managing
                    classroom attendance.
                </div>
            </div>
        """)


def teacher_tab_attendance_records():
    db_start = time.perf_counter()
    teacher_id = st.session_state.teacher_data['teacher_id']

    st.html("""
        <div style="margin-bottom: 18px;">
            <div style="
                font-size: 27px;
                font-weight: 700;
                color: #302923;
                letter-spacing: -0.025em;
            ">
                Attendance Records
            </div>
            <div style="
                font-size: 13.5px;
                color: #81766D;
                margin-top: 4px;
            ">
                View and track attendance summaries for your classes.
            </div>
        </div>
    """)

    records = get_attendance_for_teacher(teacher_id)
    db_end = time.perf_counter()

    print(f"Attendance records DB request: {db_end - db_start:.4f} seconds")

    if not records:
        st.html("""
            <div style="
                background: white;
                border: 1px solid #DECFC2;
                border-radius: 12px;
                padding: 42px 20px;
                text-align: center;
            ">
                <div style="font-size: 34px; margin-bottom: 10px;">📋</div>
                <div style="
                    font-size: 17px;
                    font-weight: 650;
                    color: #302923;
                    margin-bottom: 6px;
                ">
                    No Attendance Records Yet
                </div>
                <div style="
                    font-size: 13px;
                    color: #81766D;
                ">
                    Your attendance summaries will appear here after you take attendance.
                </div>
            </div>
        """)
        return

    data = []

    for r in records:
        ts = r.get('timestamp')

        data.append({
            "ts_group": ts.split(".")[0] if ts else None,
            "Time": datetime.fromisoformat(ts).strftime("%Y-%m-%d %I:%M %p") if ts else "N/A",
            "Subject": r['subject']['name'],
            "Subject Code": r['subject']['subject_code'],
            "is_present": bool(r.get('ispresent', False))
        })

    df = pd.DataFrame(data)

    summary = df.groupby(
        ['ts_group', 'Time', 'Subject', 'Subject Code']
    ).agg(
        Present_Count=('is_present', 'sum'),
        Total_Count=('is_present', 'count')
    ).reset_index()

    summary['Attendance Stats'] = (
        summary['Present_Count'].astype(str) + " /"
        + summary['Total_Count'].astype(str) + ' Students'
    )

    display_df = (
        summary.sort_values(by='ts_group', ascending=False)
        [['Time', 'Subject', 'Subject Code', 'Attendance Stats']]
    )

    st.html("""
        <div style="
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 12px;
        ">
            <div style="
                font-size: 15px;
                font-weight: 650;
                color: #302923;
            ">
                📊 Attendance Overview
            </div>
            <div style="
                font-size: 12px;
                color: #81766D;
            ">
                Latest sessions first
            </div>
        </div>
    """)

    st.markdown("<div class='borderless-records-table'> ", unsafe_allow_html=True)
    with st.container():
        st.dataframe(
            display_df,
            width="stretch",
            hide_index=True,
            column_config={
                "Time": st.column_config.TextColumn(
                    "Date & Time",
                    width="medium"
                ),
                "Subject": st.column_config.TextColumn(
                    "Subject",
                    width="medium"
                ),
                "Subject Code": st.column_config.TextColumn(
                    "Subject Code",
                    width="small"
                ),
                "Attendance Stats": st.column_config.TextColumn(
                    "Attendance",
                    width="medium"
                )
            }
        )
    st.markdown("</div>", unsafe_allow_html=True)