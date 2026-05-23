from django.http import HttpResponse
from django.shortcuts import render
from .models import Dessert, Drink, Food

def food_list(request):
    foods = Food.objects.all()

    context = {
        'foods': foods
    }
    return render(request, 'food.html', context)
def drink_list(request):
    drinks = Drink.objects.all()

    context = {
        'drinks': drinks
    }
    return render(request, 'drinks.html', context)
def dessert_list(request):
    desserts = Dessert.objects.all()

    context = {
        'desserts': desserts
    }
    return render(request, 'desserts.html', context)
