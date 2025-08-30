from django.contrib import admin
from .models import Car, CarColorModel, CarCompany

# Register your models here.
admin.site.register(Car)
admin.site.register(CarColorModel)
admin.site.register(CarCompany)