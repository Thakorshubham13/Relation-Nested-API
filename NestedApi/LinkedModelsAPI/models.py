from django.db import models

# Create your models here.

class CarCompany(models.Model):
    car_compnay = models.CharField(max_length=250)
    
class Car(models.Model):
    car_name = models.CharField(max_length=250)
    car_fk = models.ForeignKey(CarCompany, on_delete=models.CASCADE, related_name="cars")
    
class CarColorModel(models.Model):
    car_color = models.CharField(max_length=250)
    car_model = models.IntegerField()
    car_fk  = models.ForeignKey(Car, on_delete=models.CASCADE, related_name="carcolors")
    






