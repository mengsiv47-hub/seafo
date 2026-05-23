from django.http import HttpResponse
from django.shortcuts import render

from seafoods.models import Dessert, Drink, Food
def home(request):
    return render(request, 'homepage.html')

def about(request):
    return render(request, 'aboutus.html')

def login(request):
    return render(request, 'login.html')

def food_list(request):
    
    foods = Food.objects.all()
    return render(request, 'food.html', {'Food': foods})
def drink_list(request):
    drinks = Drink.objects.all()
    return render(request, 'drinks.html', {'Drink': drinks})
def dessert_list(request):
    desserts = Dessert.objects.all()
    return render(request, 'desserts.html', {'Dessert': desserts})





