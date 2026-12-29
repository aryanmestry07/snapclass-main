from textwrap import dedent
import streamlit as st


def style_teacher_auth():

    st.markdown(dedent("""
        <style>

        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200');
        @import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200');

        :root {
            --bg-main: #FAF5F0;
            --bg-card: #FFFFFF;
            --bg-subtle: #F2E5DC;
            --bg-input: #FFFFFF;

            --primary: #e5783d;
            --primary-hover: #e86b28;

            --secondary-bg: #FFFFFF;
            --secondary-border: #DECFC2;
            --secondary-hover: #F2E5DC;

            --tertiary-bg: #F2E5DC;
            --tertiary-text: #665B54;
            --tertiary-hover: #E6D4C7;

            --text-main: #302923;
            --text-secondary: #81766D;

            --border: #DECFC2;
            --radius: 12px;
        }

        /* =================================
           GLOBAL LAYOUT & BRIGHT CANVAS
        ================================= */

        #MainMenu,
        header,
        footer {
            display: none !important;
            visibility: hidden !important;
        }

        [data-testid="stHeader"],
        [data-testid="stToolbar"],
        [data-testid="stDecoration"] {
            display: none !important;
            visibility: hidden !important;
            height: 0 !important;
        }

        html,
        body,
        [class*="st-"] {
            font-family: "Outfit", sans-serif !important;
        }

        .stApp,
        [data-testid="stAppViewContainer"],
        [data-testid="stMain"],
        [data-testid="stMainBlockContainer"] {
            background-color: #FAF5F0 !important;
            color: #302923 !important;
        }

        .block-container {
            max-width: 1080px !important;
            margin: 0 auto !important;
            padding: 0.65rem 2.25rem 2.25rem 2.25rem !important;
            background-color: #FAF5F0 !important;
        }

        [data-testid="stMainBlockContainer"] {
            padding-top: 0.65rem !important;
        }

        /* =================================
           BRANDING & HEADINGS
        ================================= */

        .teacher-brand {
            font-family: "Outfit", sans-serif !important;
            font-size: 2.25rem !important;
            font-weight: 800 !important;
            letter-spacing: -0.035em;
            color: #302923 !important;
            line-height: 1.05;
            margin: 0;
        }

        .teacher-brand span {
            color: #e5783d !important;
        }

        .auth-heading {
            font-family: "Outfit", sans-serif !important;
            font-size: 1.85rem;
            font-weight: 800;
            color: #302923 !important;
            letter-spacing: -0.025em;
            line-height: 1.15;
            margin-top: 0.4rem;
            margin-bottom: 6px;
        }

        .auth-subheading {
            font-family: "Outfit", sans-serif !important;
            font-size: 14px;
            font-weight: 400;
            color: #81766D !important;
            line-height: 1.55;
            margin-bottom: 18px;
        }

        h1, h2, h3, h4, h5, h6 {
            font-family: "Outfit", sans-serif !important;
            font-weight: 700 !important;
            color: #302923 !important;
            letter-spacing: -0.02em;
        }

        p, label, button {
            font-family: "Outfit", sans-serif !important;
        }

        [data-testid="stIconMaterial"],
        .material-symbols-rounded,
        .material-symbols-outlined {
            font-family: "Material Symbols Rounded", "Material Symbols Outlined" !important;
            font-weight: normal !important;
            font-style: normal !important;
            font-size: 20px !important;
            line-height: 1 !important;
            color: #81766D !important;
        }

        /* =================================
           CARDS & BORDERLESS OVERRIDES
        ================================= */

        div[data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #FFFFFF !important;
            border: 1px solid #DECFC2 !important;
            border-radius: 12px !important;
            padding: 1.1rem 1.3rem !important;
            box-shadow: 0 2px 10px rgba(48, 41, 35, 0.04) !important;
        }

        /* Borderless header, Manage Subjects cards, and Attendance Records table */
        div.borderless-header div[data-testid="stVerticalBlockBorderWrapper"],
        div.borderless-subject-card div[data-testid="stVerticalBlockBorderWrapper"],
        div.borderless-records-table div[data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #FAF5F0 !important;
            border: none !important;
            box-shadow: none !important;
            padding-left: 0 !important;
            padding-right: 0 !important;
        }

        /* =================================
           INPUTS & CONTROLS
        ================================= */

        .stTextInput label,
        .stSelectbox label,
        .stTextArea label,
        .stNumberInput label,
        .stDateInput label {
            color: #302923 !important;
            font-size: 13px !important;
            font-weight: 600 !important;
        }

        .stTextInput input,
        .stNumberInput input,
        .stDateInput input,
        .stTextArea textarea {
            background-color: #FFFFFF !important;
            color: #302923 !important;
            border: 1px solid #DECFC2 !important;
            border-radius: 10px !important;
            font-family: "Outfit", sans-serif !important;
            font-size: 14px !important;
            min-height: 42px;
        }

        .stTextInput input::placeholder,
        .stTextArea textarea::placeholder {
            color: #81766D !important;
        }

        .stTextInput input:focus,
        .stNumberInput input:focus,
        .stDateInput input:focus,
        .stTextArea textarea:focus {
            background-color: #FFFFFF !important;
            border-color: #C86D3B !important;
            box-shadow: 0 0 0 3px #F2E5DC !important;
        }

        .stSelectbox [data-baseweb="select"] > div {
            background-color: #FFFFFF !important;
            border-color: #DECFC2 !important;
            border-radius: 10px !important;
            min-height: 42px;
            color: #302923 !important;
        }

        /* =================================
           BUTTONS (PRIMARY / SECONDARY / TERTIARY)
        ================================= */

        div.stButton > button {
            width: 100%;
            min-height: 40px;
            background-color: #FFFFFF !important;
            color: #302923 !important;
            border: 1px solid #DECFC2 !important;
            border-radius: 10px !important;
            font-family: "Outfit", sans-serif !important;
            font-size: 13.5px !important;
            font-weight: 600 !important;
            transition: all 0.16s ease;
        }

        div.stButton > button:hover {
            background-color: #F2E5DC !important;
            border-color: #C86D3B !important;
            color: #302923 !important;
        }

        div.stButton > button[data-testid="stBaseButton-primary"] {
            min-height: 42px;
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

        div.stButton > button[data-testid="stBaseButton-secondary"] {
            background-color: #FFFFFF !important;
            color: #302923 !important;
            border: 1px solid #DECFC2 !important;
        }

        div.stButton > button[data-testid="stBaseButton-secondary"]:hover {
            background-color: #F2E5DC !important;
            border-color: #DECFC2 !important;
            color: #302923 !important;
        }

        div.stButton > button[data-testid="stBaseButton-tertiary"],
        div.tertiary-btn div.stButton > button {
            background-color: #F2E5DC !important;
            color: #665B54 !important;
            border: 1px solid #DECFC2 !important;
            font-weight: 600 !important;
        }

        div.stButton > button[data-testid="stBaseButton-tertiary"]:hover,
        div.tertiary-btn div.stButton > button:hover {
            background-color: #E6D4C7 !important;
            color: #302923 !important;
            border-color: #C86D3B !important;
        }

        div.stButton > button:disabled {
            opacity: 0.55 !important;
            cursor: not-allowed !important;
        }

        /* =================================
           DASHBOARD NAV, MEDIA & TABLE
        ================================= */

        .dashboard-nav-label {
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            color: #665B54 !important;
            background-color: #F2E5DC !important;
            display: inline-block;
            padding: 3px 9px;
            border-radius: 6px;
            margin-bottom: 10px;
        }

        [data-testid="stDataFrame"] {
            border: none !important;
            border-radius: 12px !important;
            overflow: hidden !important;
            background-color: #FFFFFF !important;
        }

        [data-testid="stImage"] img {
            border-radius: 10px !important;
            border: 1px solid #DECFC2 !important;
        }

        [data-testid="stCameraInput"] button {
            background-color: #C86D3B !important;
            color: #FFFFFF !important;
            border-color: #C86D3B !important;
            font-weight: 700 !important;
        }

        [data-testid="stCameraInput"] button:hover {
            background-color: #AD5930 !important;
            color: #FFFFFF !important;
            border-color: #AD5930 !important;
        }

        hr {
            border-color: #DECFC2 !important;
            margin: 0.75rem 0 !important;
        }

        /* =================================
           SCROLLBAR & FOOTER
        ================================= */

        ::-webkit-scrollbar {
            width: 7px;
            height: 7px;
        }

        ::-webkit-scrollbar-thumb {
            background: #C86D3B;
            border-radius: 10px;
        }

        ::-webkit-scrollbar-track {
            background: #FAF5F0;
        }

        .auth-footer {
            font-family: "Outfit", sans-serif !important;
            text-align: center;
            color: #81766D !important;
            font-size: 12px;
            font-weight: 400;
            margin-top: 32px;
        }

        @media (max-width: 768px) {
            .block-container {
                padding: 0.65rem 1rem 1.75rem 1rem !important;
            }

            .teacher-brand {
                font-size: 1.8rem !important;
            }

            .auth-heading {
                font-size: 1.55rem;
                margin-top: 0.4rem;
            }
        }

        /* Attendance Records Table */
        .borderless-records-table [data-testid="stDataFrame"] {
            background-color: white;
            color: black;
        }

        /* Table cells */
        .borderless-records-table [data-testid="stDataFrame"] div {
            color: black;
        }


        </style>
    """), unsafe_allow_html=True)