import time
from src.database.db import enroll_student_to_subject
import streamlit as st
from src.database.config  import supabase
from typing import Any, cast



@st.dialog("Enroll in Subject")
def enroll_dialog():
    st.write("Enter the subject code provided by your teacher to enroll")
    join_code = st.text_input('Subject Code', placeholder='Example: CS101')

    if st.button('Enroll now' , width='stretch'):
        if join_code:
            res = supabase.table('subject').select('subject_id, name , subject_code').eq('subject_code' , join_code).execute()
            if res.data:
                subject = cast(dict[str, Any], res.data[0])
                student_id = st.session_state.student_data['student_id']

                check = supabase.table('subject_students').select('*').eq('subject_id', subject['subject_id']).eq('student_id' , student_id).execute()
                if check.data:
                    st.warning("You are already enrolled in the program")
                else:
                    enroll_student_to_subject(student_id , subject['subject_id'])
                    st.success('Succesfully Enrolled')
                    time.sleep(1)
                    st.rerun()
        else:
            st.warning('Please enter the subject code ')


                    