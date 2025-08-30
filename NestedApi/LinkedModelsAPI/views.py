from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import CarColorModel, Car, CarCompany
from .serializers import CarSerializers, CarCompanySerializers, CarColorModelSerializers
from rest_framework import status

# Create your views here.

class CarCompanyApi(APIView):
    def get(self, request):
        carcompanies = CarCompany.objects.all()
        serializer = CarCompanySerializers(carcompanies, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = CarCompanySerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

class CarApi(APIView):
    def get(self, request):
        cars = Car.objects.all()
        serializer = CarSerializers(cars, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = CarSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
class CarColorModelApi(APIView):
    def get(self, request):
        carcolormodel = CarColorModel.objects.all()
        serializer = CarColorModelSerializers(carcolormodel, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = CarColorModelSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)