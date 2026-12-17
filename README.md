# Online Course App with Exam Feature (Django)

Final project: add an assessment (exam) feature to a Django online course app.

- `onlinecourse/models.py` — `Question`, `Choice`, `Submission` models
- `onlinecourse/admin.py` — `QuestionInline`, `ChoiceInline`, `QuestionAdmin`, `LessonAdmin`
- `onlinecourse/templates/onlinecourse/course_details_bootstrap.html` — lessons + exam form
- `onlinecourse/views.py` — `submit`, `show_exam_result`
- `onlinecourse/urls.py` — `submit` and `exam_result` paths

## Run locally

```bash
python -m venv .venv
.venv/Scripts/activate        # Windows (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
python manage.py test onlinecourse
```
