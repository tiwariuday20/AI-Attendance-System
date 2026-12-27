from datetime import datetime

import pandas as pd
import streamlit as st

from src.components.dialog_attendance_results import show_attendance_result
from src.database.config import supabase
from src.pipelines.voice_pipline import process_bulk_audio


@st.dialog('Voice Attendance')
def voice_attendance_dialog(selected_subject_id):
    st.write('Record classroom audio for the enrolled students to say “I am present.”')

    if 'voice_attendance_results' in st.session_state:
        df_results, logs = st.session_state.voice_attendance_results
        show_attendance_result(df_results, logs)
        return

    audio_data = st.audio_input('Record classroom audio')
    if not st.button('Analyze Audio', width='stretch', type='primary'):
        return
    if audio_data is None:
        st.warning('Record audio before starting the analysis.')
        return

    with st.spinner('Processing audio...'):
        enrolled_students = supabase.table('subject_student').select(
            '*, students(*)'
        ).eq('subject_id', selected_subject_id).execute().data

        if not enrolled_students:
            st.warning('No students are enrolled in this course.')
            return

        candidates = {
            int(node['students']['student_id']): node['students']['voice_embedding']
            for node in enrolled_students
            if node.get('students') and node['students'].get('voice_embedding')
        }
        if not candidates:
            st.warning('No enrolled students have voice profiles yet.')
            return

        detected_scores = process_bulk_audio(audio_data.getvalue(), candidates)
        timestamp = datetime.now().strftime('%Y-%m-%dT%H:%M:%S')
        results = []
        logs = []

        for node in enrolled_students:
            student = node['students']
            score = detected_scores.get(int(student['student_id']), 0.0)
            # NumPy similarity values can yield np.bool_, which JSON cannot encode.
            is_present = bool(score > 0)
            results.append({
                'Name': student['name'],
                'ID': student['student_id'],
                'Source': f'{score:.2f}' if is_present else '---',
                'Status': '✅ Present' if is_present else '❌ Absent',
            })
            logs.append({
                'student_id': student['student_id'],
                'subject_id': selected_subject_id,
                'timestamp': timestamp,
                'is_present': is_present,
            })

    st.session_state.voice_attendance_results = (pd.DataFrame(results), logs)
    show_attendance_result(*st.session_state.voice_attendance_results)
