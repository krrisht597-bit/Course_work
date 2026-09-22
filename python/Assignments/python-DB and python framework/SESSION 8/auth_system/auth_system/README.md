# User Authentication System (Django)

Yeh project tumhare assignment ke saare topics cover karta hai:

| Assignment Topic            | Kahan implement hai |
|------------------------------|----------------------|
| User model                   | `accounts/models.py` — custom `User` model (email unique) |
| Signup / Register             | `accounts/views.py -> register_view`, `accounts/forms.py -> RegisterForm` |
| Login                         | `accounts/views.py -> login_view`, `accounts/forms.py -> LoginForm` |
| Logout                        | `accounts/views.py -> logout_view` |
| Password hashing              | Django automatically karta hai (PBKDF2-SHA256) — `set_password()` / `check_password()` ke through. Raw password kabhi DB me save nahi hota. |
| Authentication backend        | `accounts/backends.py -> EmailOrUsernameBackend` (username YA email dono se login) |
| Navbar me logged-in username  | `accounts/templates/accounts/base.html` (navbar block) |

## Project Structure

```
auth_system/
├── manage.py
├── requirements.txt
├── auth_system/          # project settings
│   ├── settings.py
│   └── urls.py
└── accounts/              # main app
    ├── models.py          # Custom User model
    ├── forms.py           # RegisterForm, LoginForm
    ├── views.py            # register_view, login_view, logout_view, home_view
    ├── backends.py         # EmailOrUsernameBackend (custom auth backend)
    ├── urls.py
    ├── admin.py
    ├── static/accounts/style.css
    └── templates/accounts/
        ├── base.html       # navbar yahan hai
        ├── register.html
        ├── login.html
        └── home.html
```

## Kaise Chalayein (How to run)

1. **Virtual environment banao (optional but recommended):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

2. **Dependencies install karo:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Database migrate karo** (yeh `db.sqlite3` create karega):
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **(Optional) Admin user banao:**
   ```bash
   python manage.py createsuperuser
   ```

5. **Server start karo:**
   ```bash
   python manage.py runserver
   ```

6. Browser me kholo: **http://127.0.0.1:8000/**
   - `/register/` → Sign up
   - `/login/` → Login (username YA email dono chalega)
   - `/logout/` → Logout
   - `/` → Home page (protected, navbar me username dikhega)
   - `/admin/` → Django admin panel

## Important Points (assignment me explain karne ke liye)

- **Password Hashing**: Hum kabhi bhi password ko plain text me store ya compare nahi karte. `UserCreationForm.save()` internally `set_password()` call karta hai jo password ko PBKDF2-SHA256 algorithm se hash karke DB me save karta hai. Login ke waqt `check_password()` naya hash banakar stored hash se compare karta hai.
- **Custom Authentication Backend**: `EmailOrUsernameBackend` class Django ke `ModelBackend` ko extend karti hai. Yeh check karti hai ki entered value username hai ya email, phir password verify karti hai. `settings.py` me `AUTHENTICATION_BACKENDS` list me register kiya gaya hai.
- **Custom User Model**: Django ke default `User` model ke bajaye humne apna `User` model banaya (`AbstractUser` se extend karke) taaki email ko unique bana sakein. Isliye `settings.py` me `AUTH_USER_MODEL = 'accounts.User'` set kiya gaya hai — yeh project ke shuru me hi set karna zaroori hota hai.
- **Navbar username**: `base.html` me `{% if user.is_authenticated %}` check karke `{{ user.username }}` dikhaya gaya hai. Yeh Django ke built-in `auth` context processor (`django.contrib.auth.context_processors.auth`) ki wajah se kaam karta hai, jo har template me `user` object automatically available karwata hai.

## Notes

- Isme koi `db.sqlite3` file included nahi hai — `migrate` command chalane par khud ban jayegi.
- Agar tum simple default Django `User` model use karna chahte ho (custom model ki jagah), to `AUTH_USER_MODEL` line hata do aur `accounts/models.py` me User model hata do — lekin phir email-uniqueness aur custom fields nahi milenge.
