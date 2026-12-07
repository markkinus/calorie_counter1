from django.contrib import admin
from .models import FoodEntry

# Register your models here.

@admin.register(FoodEntry)
class FoodEntryAdmin(admin.ModelAdmin):
    list_display = ('food_name', 'calories', 'date')
    list_filter = ('date',)
    search_fields = ('food_name',)