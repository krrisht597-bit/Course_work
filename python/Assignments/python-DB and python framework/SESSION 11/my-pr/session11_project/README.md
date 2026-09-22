# Session 11 – Working With Media Files & User Profile

Django implementation of all 5 tasks from the session brief.

## Setup

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser   # optional, for /admin/
python manage.py runserver
```

Then visit:
- `http://127.0.0.1:8000/accounts/login/` — log in (or create a user via `createsuperuser`
  or the admin panel first)
- `http://127.0.0.1:8000/profile/edit/` — edit profile page
- `http://127.0.0.1:8000/profile/` — view your own profile

## How each task was implemented

**Task 1 — MEDIA_ROOT / MEDIA_URL**
`config/settings.py` sets:
```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'user_uploads'
```
`config/urls.py` serves media at `/media/` in development via
`static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)`.

**Task 2 — InfluencerProfile model**
`profiles/models.py` defines `InfluencerProfile` with `user` (OneToOneField),
`display_name` (CharField), `bio` (TextField), and `profile_pic`
(ImageField, `upload_to='profile_pics/'` → saved under
`user_uploads/profile_pics/`).

**Task 3 — Profile edit page**
`profiles/forms.py` (`InfluencerProfileForm`), `profiles/views.py`
(`edit_profile`), and `templates/profiles/edit_profile.html` let a logged-in
user update their display name, bio, and upload a new profile picture.

**Task 4 — Display photo with fallback**
`InfluencerProfile.has_profile_pic` checks whether a picture exists. Both
`edit_profile.html` and `view_profile.html` render
`profile.profile_pic.url` when present, otherwise fall back to
`{{ MEDIA_URL }}defaults/default_avatar.png` (a placeholder image included
under `user_uploads/defaults/`).

**Task 5 — Phone number field + validation**
`InfluencerProfile.phone_number` uses a `RegexValidator` (`^\d{10}$`) at the
model level. `InfluencerProfileForm.clean_phone_number()` re-validates and
raises a friendly `ValidationError` ("Please enter a valid 10-digit phone
number...") shown on the edit page if the number isn't exactly 10 digits.

## Project layout

```
config/            project settings, urls
profiles/          app: models, forms, views, urls, admin
templates/profiles/ base.html, login.html, edit_profile.html, view_profile.html
user_uploads/       MEDIA_ROOT (defaults/default_avatar.png ships with the repo;
                    profile_pics/ is created automatically on first upload)
```

All 5 tasks were smoke-tested with Django's test client: profile page loads
with default avatar fallback, an invalid (5-digit) phone number is rejected
with the correct error, and a valid 10-digit number saves correctly.
