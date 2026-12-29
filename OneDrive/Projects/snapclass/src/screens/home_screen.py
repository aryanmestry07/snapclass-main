import streamlit as st
from textwrap import dedent


def home_screen():

    st.markdown(dedent("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

        /* ==============================
           GLOBAL STYLING
        ============================== */

        #MainMenu,
        footer,
        header {
            visibility: hidden;
        }

        .stApp {
            background: #F7F7F5;
            font-family: "Inter", sans-serif;
            color: #141519;
        }

        /* Reduced top spacing */
        .block-container {
            max-width: 1040px !important;
            padding: 1rem 2rem 3rem 2rem !important;
            margin: 0 auto !important;
        }

        /* ==============================
           LEFT BRAND SECTION
        ============================== */

        .brand-section {
            padding-top: 3rem;
            padding-right: 1rem;
        }

        .brand-label {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: white;
            border: 1px solid #F0DFC0;
            color: #e5783d;
            padding: 7px 13px;
            border-radius: 30px;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 1px;
            text-transform: uppercase;
            margin-bottom: 25px;
        }

        .brand-dot {
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: #e5783d;
        }

        .brand-name {
            font-family: "Plus Jakarta Sans", sans-serif;
            font-size: 4.8rem;
            font-weight: 800;
            color: #141519;
            line-height: 0.98;
            letter-spacing: -0.055em;
        }

        .brand-name span {
            color: #e5783d;
        }

        .brand-tagline {
            font-family: "Inter", sans-serif;
            font-size: 12px;
            font-weight: 700;
            color: #e5783d;
            margin-top: 25px;
            letter-spacing: 2px;
        }

        .brand-description {
            color: #656975;
            font-size: 15px;
            line-height: 1.8;
            margin-top: 15px;
            max-width: 390px;
        }

        .brand-features {
            display: flex;
            flex-wrap: wrap;
            gap: 9px;
            margin-top: 28px;
        }

        .feature-item {
            background: #FFFFFF;
            border: 1px solid #E9E7E1;
            border-radius: 8px;
            padding: 8px 11px;
            color: #555965;
            font-size: 11px;
            font-weight: 600;
        }

        /* ==============================
           RIGHT PORTAL SECTION
        ============================== */

        .portal-section {
            padding-top: 1rem;
        }

        .portal-heading {
            font-family: "Plus Jakarta Sans", sans-serif;
            font-size: 25px;
            font-weight: 700;
            color: #141519;
            letter-spacing: -0.7px;
            margin-bottom: 5px;
        }

        .portal-subheading {
            font-size: 13px;
            color: #858995;
            margin-bottom: 22px;
        }

        .portal-card {
            background: #FFFFFF;
            border: 1px solid #E8E6E1;
            border-radius: 14px;
            padding: 21px;
            margin-bottom: 12px;
            box-shadow: 0 3px 12px rgba(20, 21, 25, 0.035);
            transition: all 0.2s ease;
        }

        .portal-card:hover {
            border-color: #E2C47E;
            box-shadow: 0 7px 20px rgba(20, 21, 25, 0.065);
            transform: translateY(-2px);
        }

        .portal-header {
            display: flex;
            align-items: center;
            gap: 13px;
        }

        .portal-icon {
            width: 43px;
            height: 43px;
            min-width: 43px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: #FBF4E6;
            border: 1px solid #F1E6D0;
            border-radius: 11px;
            font-size: 21px;
        }

        .portal-title {
            font-family: "Plus Jakarta Sans", sans-serif;
            font-size: 17px;
            font-weight: 700;
            color: #141519;
        }

        .portal-role {
            color: #A17A28;
            font-size: 10px;
            font-weight: 700;
            letter-spacing: 0.8px;
            text-transform: uppercase;
            margin-top: 3px;
        }

        .portal-description {
            color: #656975;
            font-size: 13px;
            line-height: 1.6;
            margin-top: 13px;
        }

        /* ==============================
           BUTTONS
        ============================== */

        div.stButton > button {
            width: 100%;
            min-height: 43px;
            background: #17191F;
            color: #FFFFFF;
            border: 1px solid #17191F;
            border-radius: 9px;
            font-family: "Inter", sans-serif;
            font-size: 13px;
            font-weight: 600;
            transition: all 0.2s ease;
        }

        div.stButton > button:hover {
            background: #D49A1A;
            color: #141519;
            border-color: #D49A1A;
        }

        div.stButton > button:focus:not(:active) {
            border-color: #D49A1A;
            color: #141519;
            box-shadow: 0 0 0 2px rgba(212, 154, 26, 0.2);
        }

        /* ==============================
           RESPONSIVE
        ============================== */

        @media (max-width: 768px) {

            .block-container {
                padding: 2rem 1.2rem !important;
            }

            .brand-section {
                padding-top: 3rem;
                padding-bottom: 2rem;
            }

            .portal-section {
                padding-top: 0;
            }

            .brand-name {
                font-size: 3.6rem;
            }

        }

        </style>
    """), unsafe_allow_html=True)

    left, right = st.columns([1.05, 1], gap="large")

    # ==============================
    # LEFT SECTION
    # ==============================

    with left:

        st.html(dedent("""
            <div class="brand-section">

                <div class="brand-label">
                    <span class="brand-dot"></span>
                    Classroom Workspace
                </div>

                <div class="brand-name">
                    SNAP<br>
                    <span>CLASS.</span>
                </div>

                <div class="brand-tagline">
                    SMART ATTENDANCE MANAGEMENT
                </div>

                <div class="brand-description">
                    Simplifying classroom attendance.
                    A single platform connecting teachers
                    and students through smarter attendance
                    management.
                </div>

                <div class="brand-features">
                    <div class="feature-item">⚡ Fast Check-In</div>
                    <div class="feature-item">📊 Attendance Records</div>
                    <div class="feature-item">🎓 Student Access</div>
                </div>

            </div>
        """))

    # ==============================
    # RIGHT SECTION
    # ==============================

    with right:

        st.html(dedent("""
            <div class="portal-section">

                <div class="portal-heading">
                    Get Started
                </div>

                <div class="portal-subheading">
                    Choose your workspace to continue.
                </div>

                <div class="portal-card">

                    <div class="portal-header">
                        <div class="portal-icon">🎓</div>

                        <div>
                            <div class="portal-title">
                                Student Portal
                            </div>

                            <div class="portal-role">
                                Learner Workspace
                            </div>
                        </div>
                    </div>

                    <div class="portal-description">
                        Access your attendance records
                        and student dashboard.
                    </div>

                </div>

            </div>
        """))

        if st.button(
            "Continue as Student →",
            key="student_login"
        ):
            st.session_state["login_type"] = "student"
            st.rerun()

        st.html(dedent("""
            <div class="portal-card">

                <div class="portal-header">
                    <div class="portal-icon">👨‍🏫</div>

                    <div>
                        <div class="portal-title">
                            Teacher Portal
                        </div>

                        <div class="portal-role">
                            Faculty Workspace
                        </div>
                    </div>
                </div>

                <div class="portal-description">
                    Manage your classes, students
                    and classroom attendance.
                </div>

            </div>
        """))

        if st.button(
            "Continue as Teacher →",
            key="teacher_login"
        ):
            st.session_state["login_type"] = "teacher"
            st.rerun()