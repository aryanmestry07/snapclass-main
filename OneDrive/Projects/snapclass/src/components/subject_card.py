import streamlit as st
from textwrap import dedent
from html import escape


def subject_card(name, code, section, stats=None, footer_callback=None):

    name = escape(str(name))
    code = escape(str(code))
    section = escape(str(section))

    html = f"""
    <div style="
        background: #FFFFFF;
        padding: 22px 24px;
        border: 1px solid #EAE3D8;
        border-left: 5px solid #E6B94F;
        border-radius: 12px;
        margin-bottom: 12px;
        box-shadow: 0 2px 8px rgba(41,43,50,0.04);
    ">

        <h3 style="
            margin: 0;
            color: #292B32;
            font-family: 'Outfit', sans-serif;
            font-size: 1.35rem;
            font-weight: 600;
        ">
            {name}
        </h3>

        <div style="
            color: #777B85;
            margin-top: 12px;
            font-family: 'Outfit', sans-serif;
            font-size: 0.9rem;
        ">
            Code:
            <span style="
                background: #FFF4D8;
                color: #946B13;
                padding: 4px 10px;
                border-radius: 6px;
                font-weight: 600;
            ">
                {code}
            </span>

            <span style="margin-left: 10px;">
                Section: <b style="color: #292B32;">{section}</b>
            </span>
        </div>
    """

    if stats:

        html += """
        <div style="
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
            margin-top: 20px;
        ">
        """

        for icon, label, value in stats:

            html += f"""
            <div style="
                background: #FFF9EF;
                border: 1px solid #F0E8D9;
                padding: 9px 14px;
                border-radius: 8px;
                font-family: 'Outfit', sans-serif;
                font-size: 0.9rem;
                color: #777B85;
            ">
                <span>{icon}</span>
                <b style="color: #292B32;">{escape(str(value))}</b>
                {escape(str(label))}
            </div>
            """

        html += "</div>"

    html += "</div>"

    st.html(dedent(html))

    if footer_callback:
        footer_callback()