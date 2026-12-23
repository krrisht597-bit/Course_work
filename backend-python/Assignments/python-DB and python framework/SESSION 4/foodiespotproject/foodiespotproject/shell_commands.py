# Task 5: python manage.py shell mein ye commands ek-ek karke chalao

from foodiespot.models import Restaurant, Cuisine

# Step 1: 2 Cuisine objects banao
italian = Cuisine.objects.create(name="Italian", description="Pasta, pizza aur olive oil based cuisine")
chinese = Cuisine.objects.create(name="Chinese", description="Stir-fry aur noodles based cuisine")

# Step 2: 3 Restaurant objects banao (har ek ko kisi cuisine se link karo)
Restaurant.objects.create(name="Pizza Palace", location="Ahmedabad", rating=4.5, cuisine=italian)
Restaurant.objects.create(name="Pasta House", location="Surat", rating=3.8, cuisine=italian)
Restaurant.objects.create(name="Dragon Wok", location="Vadodara", rating=4.2, cuisine=chinese)

# Step 3: Rating 4.0 se zyada wale restaurants fetch karo
top_restaurants = Restaurant.objects.filter(rating__gt=4.0)

# Step 4: Unke naam print karo
for r in top_restaurants:
    print(r.name)

# Expected output:
# Pizza Palace
# Dragon Wok
