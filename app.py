import time

import streamlit as st

from src.ui.base_layout import (
    style_base_layout,
    style_background_home,
    style_background_dashboard
)


def main():
    st.set_page_config(
        page_title = "SnapClass - Making Attendance faster using AI"
    )
    start = time.perf_counter()

    style_base_layout()

    print("Base layout:", time.perf_counter() - start)

    if 'login_type' not in st.session_state:
        st.session_state['login_type'] = None

    match st.session_state['login_type']:

        case 'teacher':
            t = time.perf_counter()

            style_background_dashboard()

            print("Dashboard styling:", time.perf_counter() - t)

            t = time.perf_counter()
            from src.screens.teacher_screen import teacher_screen
            print("Teacher import:", time.perf_counter() - t)

            teacher_screen()

        case 'student':
            t = time.perf_counter()

            style_background_dashboard()

            print("Dashboard styling:", time.perf_counter() - t)

            t = time.perf_counter()
            from src.screens.student_screen import student_screen
            print("Student import:", time.perf_counter() - t)

            t = time.perf_counter()
            student_screen()
            print("Student screen execution:", time.perf_counter() - t)

        case None:
            style_background_home()

            from src.screens.home_screen import home_screen
            home_screen()

    join_code = st.query_params.get('join-code')

    if join_code:

        if st.session_state.login_type != 'student':
            st.session_state.login_type = 'student'
            st.rerun()

        if (
            st.session_state.get('is_logged_in')
            and st.session_state.get('user_role') == 'student'
        ):
            from src.components.dialog_auto_enroll import auto_enroll_dialog
            auto_enroll_dialog(join_code)


if __name__ == "__main__":
    main()