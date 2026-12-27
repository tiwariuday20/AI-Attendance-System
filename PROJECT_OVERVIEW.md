# SnapClass project overview

## Short description

SnapClass is a Streamlit app that helps teachers record classroom attendance with face or voice recognition and lets students join classes and review attendance.

## Extended description

SnapClass provides separate teacher and student portals backed by Supabase. Teachers create subjects, share a subject code or QR join link, and prepare attendance from classroom photos or recorded audio. The app matches faces or voices against student profiles, presents a proposed attendance list for teacher review, and stores confirmed records. Students can create a profile, enroll in a subject, and view their attendance history.

## Problem and goal

Manual roll calls take class time and attendance records can be cumbersome to organize. SnapClass explores a camera- and audio-assisted workflow that keeps the teacher in control of reviewing and confirming each attendance session.

## Primary users

- **Teachers:** create subjects, share enrollment information, prepare attendance, and review past records.
- **Students:** create a profile, enroll in subjects, and check attendance history.

## Core workflows

1. A student registers with a name and a face sample, with an optional voice sample.
2. A teacher creates a subject and shares its enrollment code or QR link.
3. The student enrolls using the code or link.
4. The teacher chooses the subject and supplies classroom photos or audio.
5. SnapClass matches input against student profiles and prepares attendance results.
6. The teacher reviews and confirms the results for storage.

## Technology

- Python and Streamlit for the application.
- Supabase and PostgREST for data storage and queries.
- dlib face descriptors and scikit-learn for face matching.
- Resemblyzer and librosa for voice matching.
- pandas for attendance review and summaries.
- Segno for QR codes.

## Project status

SnapClass is an active prototype. Recognition-assisted results require human review. Subject card totals currently display zero because summary-count retrieval has not been connected. See [`README.md`](README.md) for setup and implementation notes.

