import streamlit as st


def header_home():

    st.markdown("""
        <style>

        .home-header {
            text-align: center;
            padding-top: 55px;
            margin-bottom: 55px;
        }

        .brand-icon {
            font-size: 35px;
            margin-bottom: 10px;
            color: #FFD700;
        }

        .brand-name {
            font-family: "Climate Crisis", sans-serif;
            font-size: 3.2rem;
            color: #ffffff;
            letter-spacing: 1px;
        }

        .brand-name span {
            color: #FFD700;
        }

        .brand-tagline {
            font-family: "Outfit", sans-serif;
            color: #aaaaaa;
            font-size: 15px;
            margin-top: 12px;
            letter-spacing: 1px;
        }

        </style>

        <div class="home-header">

            <div class="brand-name">
                SNAP <span>CLASS</span>
            </div>

            <div class="brand-tagline">
                ATTENDANCE MANAGEMENT MADE SIMPLE
            </div>

        </div>
    """, unsafe_allow_html=True)