# SnapClass

SnapClass is a Streamlit classroom attendance app for teachers and students. Teachers can create classes, share enrollment codes, and record attendance from classroom photos or audio. Students can register a profile, join a class, and review their attendance history.

## Project at a glance

- **Purpose:** make classroom attendance easier to take and review.
- **Users:** teachers managing classes and students joining those classes.
- **Interface:** Streamlit web app.
- **Database:** Supabase with PostgREST.
- **Recognition:** dlib face embeddings and a scikit-learn classifier; Resemblyzer voice embeddings and similarity matching.

## Features

### Teacher portal

- Create subjects with a code, name, and section.
- Share a subject code and QR link with students.
- Capture classroom photos with a camera or upload image files.
- Review face-based attendance results before saving them.
- Record classroom audio and review voice-based attendance results before saving.
- View attendance records grouped by class session.

### Student portal

- Register with a name and face profile; voice profile enrollment is optional.
- Sign in by presenting a face to the camera.
- Enroll in a subject by entering its code or opening a shared join link.
- View enrolled subjects and attendance history.
- Unenroll from a subject.

## How it works

1. A student creates a profile. SnapClass stores the student's face embedding and, when provided, a voice embedding in Supabase.
2. The teacher creates a subject and shares its code or QR link.
3. The student joins the subject from the student portal or join link.
4. The teacher selects the subject, captures or uploads classroom photos, or records audio.
5. SnapClass compares the input with enrolled student profiles and builds a proposed attendance list.
6. The teacher reviews and confirms the list. Confirmed records are stored in Supabase.

## Tech stack

| Area | Tools |
| --- | --- |
| Web UI | Streamlit |
| Database API | Supabase Python client and PostgREST |
| Face recognition | dlib, `face_recognition_models`, NumPy, scikit-learn |
| Voice recognition | Resemblyzer, librosa, NumPy |
| Attendance tables and reports | pandas |
| QR code generation | Segno |

Dependencies are listed in [`requirements.txt`](requirements.txt).

## Run locally

### 1. Create a Python environment

Python 3.11 or newer is recommended. From the project root, run:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 2. Configure Supabase

Create `.streamlit/secrets.toml` and add your Supabase project URL and API key:

```toml
SUPABASE_URL = "https://your-project.supabase.co"
SUPABASE_KEY = "your-supabase-api-key"
```

The application reads these values in [`src/database/config.py`](src/database/config.py). Keep the real secrets file private; `.streamlit/` is ignored by Git. Do not put a service-role key in a public repository or client-side code.

The Supabase project must have the tables and relationships described below. The API role configured for the app needs the corresponding table privileges for the operations the app performs. If PostgREST reports a permission error, grant access to that role in Supabase; changing the Python query does not grant database privileges.

### 3. Start SnapClass

```powershell
streamlit run app.py
```

Streamlit prints the local address in the terminal, usually `http://localhost:8501`.

## Supabase data model

The code expects these public tables and columns. Keep the table names as they exist in the current project, including `attendence_logs`.

| Table | Columns used by SnapClass |
| --- | --- |
| `teachers` | `teacher_id`, `user_name`, `password`, `name` |
| `students` | `student_id`, `name`, `face_embedding`, `voice_embedding` |
| `subjects` | `subject_id`, `subject_code`, `name`, `section`, `teacher_id` |
| `subject_student` | `student_id`, `subject_id` |
| `attendence_logs` | `student_id`, `subject_id`, `timestamp`, `is_present` |

Foreign keys are needed for the embedded PostgREST queries: `subject_student.student_id` to `students.student_id`, `subject_student.subject_id` to `subjects.subject_id`, and the two corresponding student and subject references in `attendence_logs`.

## Project layout

```text
app.py                         Streamlit entry point and portal routing
src/screens/                   Home, teacher, and student screens
src/components/                Subject cards, forms, and attendance dialogs
src/database/                  Supabase client and database operations
src/pipelines/                 Face and voice recognition workflows
src/ui/                        Shared page styling
assets/                        Local visual assets
requirements.txt               Python dependencies
```

## Current scope and notes

- Attendance recognition produces a proposed result for teacher review; the teacher confirms before records are saved.
- Face and voice matching depend on the quality of enrollment samples, classroom input, and the stored profiles. Review results before saving.
- The subject cards currently initialize student and class totals to zero in `get_teacher_subjects`; those summary counts are not calculated from Supabase yet.
- The share dialog currently builds its join URL using the deployed SnapClass host. Update that host if the app is deployed at a different address.

## Privacy and credentials

Face and voice embeddings are biometric data. Use this app only with appropriate participant notice and consent, restrict database access, and protect Supabase credentials. Never commit `.streamlit/secrets.toml` or real student data.

