# Django Email Sending Demo (Full Project)

Ye ek **complete, runnable Django project** hai jisme SMTP setup, HTML email
templates, aur signup par welcome-email bhejne ka poora kaam already wired hai.

```
django_email_project/
├── manage.py                     <-- yehi missing tha pehle
├── requirements.txt
├── .env.example
├── django_email_project/         <-- project settings
│   ├── settings.py
│   ├── urls.py
│   └── ...
└── emailapp/                     <-- app: email logic yaha hai
    ├── apps.py
    ├── signals.py                <-- post_save signal -> welcome email
    ├── utils.py                  <-- send_html_email(), send_welcome_email()
    ├── views.py / urls.py        <-- demo signup form
    ├── migrations/
    └── templates/emails/
        ├── base_email.html
        └── welcome_email.html
```

---

## Setup Steps (isi order me chalao)

```bash
# 1. Project folder me jao
cd django_email_project

# 2. (Recommended) virtual environment banao
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

# 3. Dependencies install karo
pip install -r requirements.txt

# 4. .env file banao (.env.example ko copy karke)
copy .env.example .env        # Windows
# cp .env.example .env        # Mac/Linux

# .env file kholo aur apna Gmail + App Password daalo:
#   EMAIL_HOST_USER=yourapp@gmail.com
#   EMAIL_HOST_PASSWORD=your-16-digit-app-password

# 5. Migrations run karo
python manage.py makemigrations
python manage.py migrate

# 6. Superuser banao (admin panel ke liye, optional)
python manage.py createsuperuser

# 7. Server chalao
python manage.py runserver
```

Ab browser me jao: **http://127.0.0.1:8000/signup/**
Naya user create karte hi welcome email automatically chala jayega uske email par.

---

## Real email bhejne se pehle: Gmail App Password kaise banaye

1. Google Account → Security → 2-Step Verification ON karo
2. Security → **App Passwords** → naya password generate karo ("Mail" ke liye)
3. Ye 16-digit password `.env` file ke `EMAIL_HOST_PASSWORD` me daalo
   (normal Gmail login password kaam NAHI karega)

---

## Bina real email bheje test karna (Console Backend)

`django_email_project/settings.py` me ye line uncomment kar do (already file me
comment ke roop me maujood hai, end me):

```python
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
```

Ab email terminal me print hoga, inbox me nahi jayega — testing ke liye best.

---

## Manually welcome email test karna (shell se)

```bash
python manage.py shell
```
```python
from django.contrib.auth import get_user_model
from emailapp.utils import send_welcome_email

User = get_user_model()
user = User.objects.first()
send_welcome_email(user)
```

---

## Important Notes

- `manage.py` file **project root** (`django_email_project/`) me hoti hai —
  isliye hamesha usi folder se `python manage.py ...` commands chalao.
- `emailapp` already `INSTALLED_APPS` me register hai (`settings.py`).
- Signal (`emailapp/signals.py`) `User` model ke `post_save` par listen karta
  hai — koi bhi naya user create hoga (signup form, admin panel, ya shell se),
  welcome email automatically trigger ho jayegi.
