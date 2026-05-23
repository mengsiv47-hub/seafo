from django.urls import path

# from my_project import views
from . import view


urlpatterns = [

    path('Food/', view.food_list, name='food_list'),
    path('Drinks/', view.drink_list, name='drinks'),
    path('Desserts/', view.dessert_list, name='desserts'),
]


