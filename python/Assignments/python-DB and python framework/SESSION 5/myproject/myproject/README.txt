DJANGO ADMIN CUSTOMIZATION - SESSION 5 ASSIGNMENT
====================================================

PROJECT ALREADY FULLY SET UP:
- Django project "myproject" created
- App "restaurants" created and registered in settings.py
- Restaurant model created (name, cuisine, rating)
- Migrations already applied (database db.sqlite3 included)
- Admin panel customized (list_display, search_fields, list_filter)
- A superuser is already created for you:
      Username: admin
      Password: admin123

HOW TO RUN THIS PROJECT (Windows):
------------------------------------
1. Extract this zip file anywhere (e.g. Desktop)

2. Open terminal (cmd or PowerShell) INSIDE the extracted "myproject" folder
   (the folder that directly contains manage.py)

3. Install Django (only once):
      pip install django

4. Run the server:
      python manage.py runserver

5. Open your browser and go to:
      http://127.0.0.1:8000/admin/

6. Login with:
      Username: admin
      Password: admin123

7. You will see "Restaurants" in the admin panel.
   - Click "Add Restaurant" to add a few restaurants (name, cuisine, rating)
   - You will see the list_display columns (name, cuisine, rating)
   - You will see a search box (search by name or cuisine)
   - You will see a filter panel on the right (filter by cuisine)


FILE STRUCTURE:
------------------------------------
myproject/
  manage.py
  myproject/
      settings.py   -> restaurants app registered here
      urls.py
  restaurants/
      models.py     -> Restaurant model (Task 2)
      admin.py      -> list_display, search_fields, list_filter (Tasks 3,4,5)
      migrations/


IF YOU WANT TO CREATE YOUR OWN SUPERUSER INSTEAD:
------------------------------------
Delete the file "db.sqlite3", then run:
      python manage.py migrate
      python manage.py createsuperuser
(follow the prompts to set your own username/password)
