from django.db import models


class Restaurant(models.Model):
    """
    Task 1: Restaurant model with fields name, cuisine, and rating.
    """
    name = models.CharField(max_length=200)
    cuisine = models.CharField(max_length=100)
    rating = models.DecimalField(max_digits=3, decimal_places=1)

    def __str__(self):
        return self.name
