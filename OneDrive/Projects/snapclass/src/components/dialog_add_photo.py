from PIL import Image
import streamlit as st


def switch_to_camera():
    st.session_state.photo_tab = 'camera'


def switch_to_upload():
    st.session_state.photo_tab = 'upload'


@st.dialog("Add Classroom Photos", width="medium")
def add_photos_dialog():

    if 'photo_tab' not in st.session_state:
        st.session_state.photo_tab = 'camera'

    if 'attendance_images' not in st.session_state:
        st.session_state.attendance_images = []

    st.caption("Capture classroom photos or upload existing images.")

    # Photo selection buttons
    t1, t2 = st.columns(2)

    with t1:
        st.button(
            "📸 Camera",
            width="stretch",
            type='primary' if st.session_state.photo_tab == 'camera' else 'secondary',
            on_click=switch_to_camera,
            key="camera_tab"
        )

    with t2:
        st.button(
            "📁 Upload",
            width="stretch",
            type='primary' if st.session_state.photo_tab == 'upload' else 'secondary',
            on_click=switch_to_upload,
            key="upload_tab"
        )

    st.divider()

    # Camera section
    if st.session_state.photo_tab == 'camera':

        st.markdown("**Capture Classroom Photo**")

        cam_photo = st.camera_input(
            "Take Snapshot",
            key='dialog_cam'
        )

        if cam_photo:
            image = Image.open(cam_photo).convert('RGB')

            st.session_state.attendance_images.append(image)

            st.toast('Photo captured successfully!')
            st.rerun()

    # Upload section
    elif st.session_state.photo_tab == 'upload':

        st.markdown("**Upload Classroom Photos**")

        uploaded_files = st.file_uploader(
            "Choose image files",
            type=['jpg', 'jpeg', 'png'],
            accept_multiple_files=True,
            key='dialog_upload'
        )

        if uploaded_files:
            for file in uploaded_files:
                image = Image.open(file).convert('RGB')
                st.session_state.attendance_images.append(image)

            st.toast('Photos uploaded successfully!')
            st.rerun()

    st.divider()

    # Bottom section
    photo_count = len(st.session_state.attendance_images)

    col1, col2 = st.columns([2, 1], vertical_alignment="center")

    with col1:
        st.html(f"""
            <div style="
                background: #FBF4E6;
                border: 1px solid #E6D7B9;
                border-radius: 9px;
                padding: 10px 14px;
                display: flex;
                justify-content: space-between;
                align-items: center;
            ">
                <span style="color: #777B85; font-size: 13px;">
                    📷 Photos added
                </span>
                <span style="
                    color: #946B13;
                    font-size: 16px;
                    font-weight: 700;
                ">
                    {photo_count}
                </span>
            </div>
        """)

    with col2:
        if st.button(
            "Done",
            type='primary',
            width='stretch'
        ):
            st.session_state.photo_tab = 'camera'
            st.rerun()