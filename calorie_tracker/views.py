from django.shortcuts import render, redirect
from .models import FoodEntry
from django.utils import timezone

# Create your views here.

def dashboard(request):
    if request.method == 'POST':
        action = request.POST.get('action')

        # Handle adding a new food entry
        if action == 'add':
            food_name = request.POST.get('food_name')
            calories = request.POST.get('calories')

            if food_name and calories:
                FoodEntry.objects.create(food_name=food_name, calories=calories)

        # Handle updating an existing food entry
        elif action == 'update':
            food_id = request.POST.get('food_id')

            food_entry = FoodEntry.objects.get(id=food_id)

            food_entry.food_name = request.POST.get('food_name')
            food_entry.calories = request.POST.get('calories')
            food_entry.save()

        # Handle deleting a food entry
        elif action == 'delete':
            food_id = request.POST.get('food_id')

            food_entry = FoodEntry.objects.get(id=food_id)
            food_entry.delete()

        # Handle resetting the food entries for today
        elif action == 'reset':
            # Delete all food entries for today
            today = timezone.localdate()

            FoodEntry.objects.filter(date__date=today).delete()

            # After handling the POST request, redirect to the dashboard to prevent resubmission on page refresh
            return redirect('dashboard')


    # get today's date 
    today = timezone.localdate()

    # filter food entries for today
    food_entries = FoodEntry.objects.filter(date__date=today)

    # calculate total calories for today
    total_calories = sum(entry.calories for entry in food_entries)

    # sends the food entries to the dashboard.html template
    return render(request, 'calorie_tracker/dashboard.html', {
        'food_entries': food_entries,
        'total_calories': total_calories
    })
