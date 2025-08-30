
from django.urls import path
from .views import CarCompanyApi, CarApi, CarColorModelApi

urlpatterns = [
    path('companies/', CarCompanyApi.as_view(), name='company_api'),
    path('cars/', CarApi.as_view(), name='car_api'),
    path('colors/', CarColorModelApi.as_view(), name='color_api'),
]
