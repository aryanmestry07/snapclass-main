from textwrap import dedent
import streamlit as st


def style_base_layout():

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

        #MainMenu, header, footer {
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

        html, body, [class*="st-"] {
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
            padding: 0.45rem 2.25rem 2rem 2.25rem !important;
            background-color: #FAF5F0 !important;
        }

        [data-testid="stMainBlockContainer"] {
            padding-top: 0.45rem !important;
        }

        [data-testid="stMainBlockContainer"] > div > div > div:first-child {
            margin-top: 0 !important;
            padding-top: 0 !important;
        }

        /* =================================
           TYPOGRAPHY & BRANDING
        ================================= */

        .teacher-brand {
            font-family: "Outfit", sans-serif !important;
            font-size: 2.25rem !important;
            font-weight: 800 !important;
            letter-spacing: -0.035em;
            line-height: 1.05;
            margin: 0 !important;
            padding: 0 !important;
            color: #302923 !important;
        }

        .teacher-brand span {
            color: #C86D3B !important;
        }

        .section-kicker {
            display: inline-block;
            font-size: 10.5px;
            font-weight: 700;
            letter-spacing: 0.1em;
            text-transform: uppercase;
            color: #665B54 !important;
            background-color: #F2E5DC !important;
            padding: 3px 9px;
            border-radius: 6px;
            margin-top: 0 !important;
            margin-bottom: 4px;
        }

        h1, h2, h3, h4, h5, h6 {
            font-family: "Outfit", sans-serif !important;
            color: #302923 !important;
            font-weight: 700 !important;
            letter-spacing: -0.025em;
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
        }

        /* =================================
           CARDS, BUTTONS & DIVIDERS
        ================================= */

        div[data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #FFFFFF !important;
            border: 1px solid #DECFC2 !important;
            border-radius: 12px !important;
            padding: 1rem 1.3rem !important;
            box-shadow: 0 2px 10px rgba(48, 41, 35, 0.04) !important;
        }

        /* Secondary / Default Button */
        div.stButton > button {
            width: 100%;
            min-height: 40px;
            background-color: #FFFFFF !important;
            color: #302923 !important;
            border: 1px solid #DECFC2 !important;
            border-radius: 10px !important;
            font-weight: 600 !important;
            font-size: 13.5px !important;
            transition: all 0.16s ease;
        }

        div.stButton > button:hover {
            background-color: #F2E5DC !important;
            border-color: #C86D3B !important;
            color: #302923 !important;
        }

        /* Primary Button */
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

        /* Secondary Button Explicit */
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

        /* Tertiary Button (Solid surface, no transparency) */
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

        hr {
            border-color: #DECFC2 !important;
            margin: 0.7rem 0 !important;
        }

        /* =================================
           SCROLLBAR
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

        @media (max-width: 768px) {
            .block-container {
                padding: 0.45rem 1rem 1.5rem 1rem !important;
            }

            .teacher-brand {
                font-size: 1.85rem !important;
            }
        }

        </style>
    """), unsafe_allow_html=True)


def style_background_dashboard():

    st.markdown(dedent("""
        <style>
        .stApp,
        [data-testid="stAppViewContainer"],
        [data-testid="stMain"],
        [data-testid="stMainBlockContainer"] {
            background-color: #FAF5F0 !important;
            padding-top: 0.45rem !important;
        }
        </style>
    """), unsafe_allow_html=True)


def style_background_student():

    st.markdown(dedent("""
        <style>
        .stApp,
        [data-testid="stAppViewContainer"],
        [data-testid="stMain"],
        [data-testid="stMainBlockContainer"] {
            background-color: #FAF5F0 !important;
            padding-top: 0.45rem !important;
        }
        </style>
    """), unsafe_allow_html=True)


def style_background_home():

    st.markdown(dedent("""
        <style>
        .stApp,
        [data-testid="stAppViewContainer"],
        [data-testid="stMain"],
        [data-testid="stMainBlockContainer"] {
            background-color: #FAF5F0 !important;
            padding-top: 0.4rem !important;
        }
        </style>
    """), unsafe_allow_html=True)