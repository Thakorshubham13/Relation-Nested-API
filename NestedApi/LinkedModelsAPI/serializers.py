from rest_framework import serializers
from .models import Car, CarColorModel, CarCompany

class CarColorModelSerializers(serializers.ModelSerializer):
    class Meta:
        model = CarColorModel
        fields  = '__all__' 
        
class CarSerializers(serializers.ModelSerializer):
    carcolors = CarColorModelSerializers(many=True, read_only=True)
    class Meta:
        model = Car
        fields  = ['car_name', 'car_fk', 'carcolors']
         
class CarCompanySerializers(serializers.ModelSerializer):
    cars = CarSerializers(many=True, read_only=True)
    class Meta:
        model = CarCompany
        fields  = ['car_compnay', 'cars'] 