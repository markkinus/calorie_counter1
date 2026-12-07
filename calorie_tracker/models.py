from django.db import models

# Create your models here.

# food entry model

class FoodEntry(models.Model):
    food_name = models.CharField(max_length=100)
    calories = models.PositiveIntegerField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.food_name} - {self.calories} calories"
