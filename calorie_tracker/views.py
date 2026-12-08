
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import FoodEntry


def dashboard(request):
    if request.method == 'POST':
        action = request.POST.get('action')

        # Handle adding a new food entry
        if action == 'add':
            food_name = request.POST.get('food_name', '').strip()
            calories = request.POST.get('calories', '').strip()

            try:
                calories = int(calories)

                if not food_name:
                    print("Food name cannot be empty.")

                elif len(food_name) > 100:
                    print("Food name cannot exceed 100 characters.")

                elif calories < 0:
                    print("Calories cannot be negative.")

                else:
                    FoodEntry.objects.create(
                        food_name=food_name,
                        calories=calories
                    )

            except ValueError:
                print("Calories must be a valid whole number.")

        # Handle updating an existing food entry
        elif action == 'update':
            food_id = request.POST.get('food_id')
            food_name = request.POST.get('food_name', '').strip()
            calories = request.POST.get('calories', '').strip()

            try:
                calories = int(calories)

                if not food_name:
                    print("Food name cannot be empty.")

                elif len(food_name) > 100:
                    print("Food name cannot exceed 100 characters.")

                elif calories < 0:
                    print("Calories cannot be negative.")

                else:
                    food_entry = get_object_or_404(FoodEntry, id=food_id)
                    food_entry.food_name = food_name
                    food_entry.calories = calories
                    food_entry.save()

            except ValueError:
                print("Invalid calories or food ID.")

        # Handle deleting a food entry
        elif action == 'delete':
            food_id = request.POST.get('food_id')

            try:
                food_entry = get_object_or_404(FoodEntry, id=food_id)
                food_entry.delete()

            except ValueError:
                print("Invalid food entry ID.")

        # Handle resetting today's food entries
        elif action == 'reset':
            today = timezone.localdate()
            FoodEntry.objects.filter(date__date=today).delete()

        # Redirect after every POST request
        return redirect('dashboard')

    # Get today's date
    today = timezone.localdate()

    # Filter food entries for today
    food_entries = FoodEntry.objects.filter(date__date=today)

    # Calculate total calories for today
    total_calories = sum(entry.calories for entry in food_entries)

    # Send data to the dashboard template
    return render(request, 'calorie_tracker/dashboard.html', {
        'food_entries': food_entries,
        'total_calories': total_calories
    })
