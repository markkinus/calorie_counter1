from django.shortcuts import render
from .models import FoodEntry

# Create your views here.

def dashboard(request):
    food_entries = FoodEntry.objects.all()

    return render(request, 'calorie_tracker/dashboard.html', {'food_entries': food_entries})
