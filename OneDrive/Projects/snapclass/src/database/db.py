import time

import streamlit as st
from src.database.config import supabase
import bcrypt
from typing import Any, cast

def hash_password(password):
    return bcrypt.hashpw(password.encode() , bcrypt.gensalt()).decode()


def check_password(password , hashed_password):
    return bcrypt.checkpw(password.encode() , hashed_password.encode())

def check_teacher_exists(username):
    # Check for unique username , returns false if usernmae is already taken.

    response = supabase.table("teachers").select("username").eq("username" , username).execute()
    return len(response.data) > 0 



def create_teacher(username , password , name):

    data = {"username" : username , "password" : hash_password(password) , "name" : name}
    response = supabase.table("teachers").insert(data).execute()
    return response.data


def teacher_login(username , password):
    response = supabase.table("teachers").select("*").eq("username" , username).execute()
    if response.data:
        teacher = response.data[0]
        if check_password(password, teacher['password']): # type: ignore
            return teacher
    return None 



def get_all_students():
    response = supabase.table("students").select("*").execute()
    return response.data


def create_student(name, face_embedding, voice_embedding):

    data = {
        "name": name,
        "face_embedding": face_embedding,
        "voice_embedding": voice_embedding
    }

    response = supabase.table('students').insert(data).execute()

    return response.data


def create_subjects(subject_code , subject_name , subject_section , teacher_id):
    data = {"subject_code" : subject_code , "name" : subject_name , "section" : subject_section , "teacher_id" : teacher_id}
    response = supabase.table('subject').insert(data).execute()
    return response.data



@st.cache_data(ttl=30)
def get_teacher_subject(teacher_id):

    response = supabase.table('subject').select(
        "*, subject_students(count), attendance_logs(timestamp)"
    ).eq("teacher_id", teacher_id).execute()


    subjects = cast(list[dict[str, Any]], response.data or [])

    for sub in subjects:


        # Total students
        student_data = sub.get("subject_students")

        if isinstance(student_data, list) and student_data:
            total_students = student_data[0].get("count", 0) 
        else:
            total_students = 0

        sub['total_students'] = total_students 

        # Total classes
        attendance = sub.get('attendance_logs') 

        if not isinstance(attendance, list):
            attendance = []

        unique_sessions = set()

        for log in attendance:
            if isinstance(log, dict):
                timestamp = log.get('timestamp')

                if timestamp:
                    unique_sessions.add(timestamp)

        sub['total_classes'] = len(unique_sessions) 

        # Remove unnecessary nested data
        sub.pop('subject_students', None) 
        sub.pop('attendance_logs', None) 

    return subjects




def enroll_student_to_subject(student_id , subject_id):
    data = {'student_id' : student_id , 'subject_id' : subject_id}
    response = supabase.table('subject_students').insert(data).execute()
    return response.data


def unenroll_student_to_subject(student_id , subject_id):
    response = supabase.table('subject_students').delete().eq('student_id' , student_id).eq('subject_id' , subject_id).execute()
    return response.data


def get_student_subjects(student_id):
    response = supabase.table('subject_students').select('*, subject(*)').eq('student_id' , student_id).execute()
    return cast(list[dict[str, Any]], response.data or [])


def get_student_attendance(student_id):
    response = supabase.table('attendance_logs').select('*, subject(*)').eq('student_id' , student_id).execute()
    return cast(list[dict[str, Any]], response.data or [])


def create_attendance(logs):
    response = supabase.table('attendance_logs').insert(logs).execute()
    return response.data

def get_attendance_for_teacher(teacher_id):
    start = time.perf_counter()
    response = supabase.table('attendance_logs').select("*, subject!inner(*)").eq('subject.teacher_id', teacher_id).execute()
    end = time.perf_counter()

    print(f"Attendance query time: {end - start:.4f} seconds")
    print(f"Attendance records fetched: {len(response.data or [])}")


    return cast(list[dict[str, Any]], response.data or [])


def get_student_dashboard_data(student_id):
    response = supabase.rpc( "get_student_dashboard_data",{"p_student_id" : student_id}).execute()

    return cast(list[dict[str,Any]],response.data or [] )