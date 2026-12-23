from django.db import models


# Task 2: Cuisine model (pehle banao, kyunki Restaurant isse link karega)
class Cuisine(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name


# Task 1 + 2: Restaurant model with ForeignKey to Cuisine
class Restaurant(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    rating = models.FloatField()
    cuisine = models.ForeignKey(
        Cuisine,
        on_delete=models.CASCADE,
        related_name="restaurants"
    )

    def __str__(self):
        return self.name
