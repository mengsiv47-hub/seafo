from django.db import models

# Create your models here.
class Food(models.Model):
    image = models.ImageField(null=True, blank=True, upload_to='food_images/')
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return self.name
class Drink(models.Model):
    image = models.ImageField(null=True, blank=True, upload_to='drinks/')
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return self.name
class Dessert(models.Model):
    image = models.ImageField(null=True, blank=True, upload_to='dessert/')
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return self.name
