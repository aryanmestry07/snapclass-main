import streamlit as st
import segno
import io


@st.dialog("Share Class Link", width="medium")
def share_subject_dialog(subject_name, subject_code):

    app_domain = "snapclass-main-aryan.streamlit.app"
    join_url = f"{app_domain}/?join-code={subject_code}"

    # Generate QR Code
    qr = segno.make(join_url)

    out = io.BytesIO()
    qr.save(out, kind="png", scale=7, border=2)

    col1, col2 = st.columns([1.5, 1])

    # LEFT SIDE
    with col1:

        st.markdown("### 📚 Subject Details")

        st.markdown(f"""
            <div style="
                background: #FFF9EF;
                border: 1px solid #EAE3D8;
                border-radius: 10px;
                padding: 15px;
                margin-bottom: 18px;
            ">
                <div style="font-size:12px; color:#777B85;">
                    SUBJECT NAME
                </div>
                <div style="
                    font-size:19px;
                    font-weight:600;
                    color:#292B32;
                    margin-top:5px;
                ">
                    {subject_name}
                </div>
            </div>
        """, unsafe_allow_html=True)

        st.markdown("**🔑 Subject Code**")
        st.code(subject_code, language=None)

        st.markdown("**🔗 Joining Link**")
        st.code(join_url, language=None)

        st.caption("Share the subject code or joining link with your students.")

    # RIGHT SIDE
    with col2:

        st.markdown("### 📱 Scan to Join")

        st.markdown("""
            <div style="
                color:#777B85;
                font-size:13px;
                margin-bottom:12px;
            ">
                Students can scan this QR code to join your class.
            </div>
        """, unsafe_allow_html=True)

        st.image(out.getvalue(), width="stretch")
