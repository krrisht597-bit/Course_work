"""
Run with: python manage.py shell < seed_data.py
Populates the Restaurant table with sample data covering
multiple cuisine types (needed for Task 5 filter testing).
"""
from restaurants.models import Restaurant

data = [
    ("Pasta Palace", "Italian", "Downtown"),
    ("Wok This Way", "Chinese", "Uptown"),
    ("Taco Town", "Mexican", "Eastside"),
    ("La Trattoria", "Italian", "Midtown"),
    ("Dragon Garden", "Chinese", "Westside"),
    ("Curry House", "Indian", "Northside"),
]

for name, cuisine, location in data:
    Restaurant.objects.get_or_create(name=name, cuisine=cuisine, location=location)

print(f"Seeded {Restaurant.objects.count()} restaurants.")
