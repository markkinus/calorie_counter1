from django.shortcuts import render
from .models import FoodEntry
from django.utils import timezone

# Create your views here.

def dashboard(request):
    if request.method == 'POST':
        food_name = request.POST.get('food_name')
        calories = request.POST.get('calories')

        if food_name and calories:
            FoodEntry.objects.create(food_name=food_name, calories=calories)

    # get today's date 
    today = timezone.localdate()

    # filter food entries for today
    food_entries = FoodEntry.objects.filter(date__date=today)

    # calculate total calories for today
    total_calories = sum(entry.calories for entry in food_entries)

    # sends the food entries to the dashboard.html template
    return render(request, 'calorie_tracker/dashboard.html', {'food_entries': food_entries})
