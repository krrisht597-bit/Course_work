# Foodiespot Project - Session 4 Assignment

Ye project already SQLite ke sath ready hai (Task 1, 2, 3 complete):
- `foodiespot/models.py` mein Restaurant & Cuisine models bane hue hain
- Migrations already run ho chuki hain, `db.sqlite3` file ban chuki hai

## Kaise chalayein (apne PC pe)
1. Project folder ko extract karo
2. Terminal/PowerShell mein us folder mein jao jaha `manage.py` hai
3. Virtual environment banao (recommended):
   ```
   python -m venv venv
   venv\Scripts\activate      (Windows)
   ```
4. Django install karo:
   ```
   pip install django
   ```
5. Server chalao (check karne ke liye):
   ```
   python manage.py runserver
   ```

## Task 3 verify karna ho to
- DB Browser for SQLite kholo aur is folder ki `db.sqlite3` file open karo
- Ya phir: `python manage.py shell` mein jao aur `from foodiespot.models import Restaurant, Cuisine` likho

## Task 4 - MySQL pe switch karna (agar assignment mein zaroori ho)
1. MySQL server start karo apne PC pe
2. MySQL mein database banao:
   ```sql
   CREATE DATABASE foodiespot_db;
   ```
3. pymysql install karo:
   ```
   pip install pymysql
   ```
4. `foodiespotproject/__init__.py` file mein ye 2 lines add karo:
   ```python
   import pymysql
   pymysql.install_as_MySQLdb()
   ```
5. `foodiespotproject/settings.py` mein `DATABASES` ko replace karo:
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.mysql',
           'NAME': 'foodiespot_db',
           'USER': 'root',
           'PASSWORD': 'your_password',
           'HOST': 'localhost',
           'PORT': '3306',
       }
   }
   ```
6. Dobara migrations chalao:
   ```
   python manage.py makemigrations
   python manage.py migrate
   ```

## Task 5 - ORM se data add karna
`python manage.py shell` chalao, fir `shell_commands.py` file ka code
ek-ek line copy-paste karke chalao. Ye file project ke root mein hai.
