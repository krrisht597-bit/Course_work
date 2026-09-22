# Django ModelForm Project — Doctor Management

Yeh project Django **ModelForm** ke saare core concepts cover karta hai jo aapne mention kiye:
- ModelForm benefits
- Automatic form generation
- Saving form data to model
- Create DoctorForm
- Save doctor details from form

## Files kaha hain

```
doctorapp/
├── models.py         → Doctor model (database structure)
├── forms.py           → DoctorForm (ModelForm)
├── views.py           → create_doctor, update_doctor, doctor_list, delete_doctor
├── urls.py             → app-level routes
├── admin.py            → admin panel registration
└── templates/doctorapp/
    ├── doctor_form.html
    ├── doctor_list.html
    └── doctor_confirm_delete.html
```

## Setup Steps

1. Naya Django project banao (agar already nahi hai):
   ```bash
   django-admin startproject doctor_project
   cd doctor_project
   python manage.py startapp doctorapp
   ```
   Phir upar wali `doctorapp/` files ko apne project ki `doctorapp/` folder mein copy kar dein (ya seedha yeh folder use karlein).

2. `doctor_project/settings.py` mein app register karein:
   ```python
   INSTALLED_APPS = [
       ...
       'doctorapp',
   ]
   ```

3. `doctor_project/urls.py` (project-level) mein app ke URLs include karein:
   ```python
   from django.contrib import admin
   from django.urls import path, include

   urlpatterns = [
       path('admin/', admin.site.urls),
       path('doctors/', include('doctorapp.urls')),
   ]
   ```

4. Messages framework check karein (default Django projects mein already enabled hota hai):
   ```python
   INSTALLED_APPS = [..., 'django.contrib.messages', ...]
   MIDDLEWARE = [..., 'django.contrib.messages.middleware.MessageMiddleware', ...]
   ```

5. Migrations banao aur apply karo:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. Server run karo:
   ```bash
   python manage.py runserver
   ```
   Browser mein visit karo: `http://127.0.0.1:8000/doctors/`

## Topics Explained

### 1. ModelForm Benefits
- `forms.py` mein dekh sakte hain: `DoctorForm` sirf `Meta` class mein model aur fields specify karta hai — har field manually likhne ki zaroorat nahi.
- Validation automatic hoti hai (jaise `EmailField` email format check karega khud).
- `form.save()` seedha database mein record create/update kar deta hai.

### 2. Automatic Form Generation
- `Meta.fields` list ke basis par Django khud HTML form fields generate karta hai, model field types ke hisaab se (CharField → text input, EmailField → email input, etc).
- Widgets aur labels ko customize bhi kar sakte hain (jaisa forms.py mein kiya gaya hai).

### 3. Saving Form Data to Model
- `views.py` mein `create_doctor` view dekhein: `form.is_valid()` check karne ke baad `form.save()` call hota hai jo directly `Doctor` table mein naya row insert karta hai.
- `update_doctor` view same form ko `instance=doctor` ke sath use karta hai taake existing record edit ho sake.

### 4. Create DoctorForm
- `forms.py` mein `DoctorForm(forms.ModelForm)` class hi wo form hai — poore Doctor model ke fields ko wrap karta hai, plus custom validation (`clean_phone_number`) bhi add ki gayi hai.

### 5. Save Doctor Details from Form
- Poora flow: User form fill karta hai → POST request → `form.is_valid()` → `form.save()` → success message → redirect to list page.

## Extra
Admin panel se bhi doctors manage kar sakte hain:
```bash
python manage.py createsuperuser
```
Phir `http://127.0.0.1:8000/admin/` par login karke Doctors add/edit/delete kar sakte hain.
