from resemblyzer import VoiceEncoder, preprocess_wav
import numpy as np
import io
import streamlit as st
import librosa



@st.cache_resource
def load_voice_encoder():
    return VoiceEncoder()


def get_voice_embedding(audio_bytes):
    try:
        encoder = load_voice_encoder()

        audio, sr = librosa.load(io.BytesIO(audio_bytes), sr=16000)
        wav = preprocess_wav(audio)
        embedding = np.asarray(encoder.embed_utterance(wav))

        return embedding.tolist()

    except Exception as e:
        st.error(f'Voice recognition error: {e}')
        return None

def identify_speaker(new_embedding , candidates_dict, threshold = 0.65):
    if new_embedding is None or not candidates_dict:
        return None , 0.0

    best_student_id = None
    best_score = -1.0

    for student_id, stored_embedding in candidates_dict.items():
        if stored_embedding is not None:
            similarity = np.dot(new_embedding , stored_embedding)
            if similarity > best_score:
                best_score = similarity
                best_student_id = student_id

    if best_score >= threshold:
        return best_student_id , best_score

    return None, best_score


def process_bulk_audio(audio_bytes, candidate_dict, threshold = 0.65):
    try:
        encoder = load_voice_encoder()
        audio , sr = librosa.load(io.BytesIO(audio_bytes),sr=16000)
        segments = librosa.effects.split(audio, top_db=30)
        identifies_results = {}

        for start , end in segments:
            if (end-start) < sr*0.5:
                continue
            segment_audio = audio[start:end]
            wav = preprocess_wav(segment_audio)
            embedding = encoder.embed_utterance(wav)

            sid , score = identify_speaker(embedding , candidate_dict , threshold)

            if sid is not None:
                if sid not in identifies_results or score > identifies_results[sid]:
                    identifies_results[sid] = score

        return identifies_results
    except Exception as e:
        st.error("Bulk processor error")
        return {}


