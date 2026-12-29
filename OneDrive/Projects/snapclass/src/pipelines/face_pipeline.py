import streamlit as st
import dlib
import numpy as np
import face_recognition_models

from src.database.db import get_all_students

@st.cache_resource
def load_dlib_models():
    detector = dlib.get_frontal_face_detector() # pyright: ignore[reportAttributeAccessIssue]   
    # Detects faces in an image     

    sp = dlib.shape_predictor( # type: ignore
        face_recognition_models.pose_predictor_model_location()
        # Detects 68 facial landmarks
    )

    facearc = dlib.face_recognition_model_v1( # pyright: ignore[reportAttributeAccessIssue]
        face_recognition_models.face_recognition_model_location()
    )
        # Generates 128-dimensional face embeddings.


    return detector , sp , facearc



def get_face_embeddings(image_np):
    detector , sp , facearc = load_dlib_models()
    faces = detector(image_np,1)      # all the faces in the image

    encodings = []

    for face in faces:                # each face in the image
        shape = sp(image_np ,face)
        face_descriptor = facearc.compute_face_descriptor(image_np , shape , 1)  #128 embeddings

        encodings.append(np.array(face_descriptor))

    return encodings


def get_trained_model():
    from sklearn.svm import SVC
    X = []               # stores embedding
    y = []               # stores  id's of students

    student_db = get_all_students()

    if not student_db:
        return None

    for student in student_db:
        embedding = student.get('face_embedding') # type: ignore
        if embedding:
            X.append(embedding)
            y.append(student.get('student_id')) # type: ignore

    if len(X) == 0:
        return 0

    X = np.array(X , dtype= 'float64')
    y = np.array(y)

    model = SVC(kernel= 'linear' , probability=True , class_weight = 'balanced')
    try:
        model.fit(X ,y)
    except ValueError:
        pass

    return {'model' : model , 'X': X , 'y': y}



def train_classifier():
    st.cache_resource.clear()
    model_data = get_trained_model()
    return bool(model_data)



def predict_attendance(class_image_np):
    encodings = get_face_embeddings(class_image_np)

    detected_students = {}

    model_data = get_trained_model()

    if not model_data:
          return detected_students , [] , len(encodings)

    model = model_data['model']
    X_train = model_data['X']
    y_train = model_data['y']

    all_students = sorted(list(set(y_train)))

    for encoding in encodings:
        if len(detected_students) >= 2:
              predicted_id = int(model.predict([encoding])[0])
        else:
              predicted_id = int(all_students[0])

        student_index = np.where(y_train == predicted_id)[0][0]

        student_embedding = X_train[student_index]

        best_match_score = np.linalg.norm(student_embedding - encoding)
        resemblance_threshold = 0.6

        if best_match_score <= resemblance_threshold:
              detected_students[predicted_id] = True

    return detected_students, all_students , len(encodings)
