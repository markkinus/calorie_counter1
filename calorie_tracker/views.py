from django.shortcuts import render
from .models import FoodEntry

# Create your views here.

def dashboard(request):
    if request.method == 'POST':
        food_name = request.POST.get('food_name')
        calories = request.POST.get('calories')

        if food_name and calories:
            FoodEntry.objects.create(food_name=food_name, calories=calories)
    food_entries = FoodEntry.objects.all()

    # sends the food entries to the dashboard.html template
    return render(request, 'calorie_tracker/dashboard.html', {'food_entries': food_entries})
