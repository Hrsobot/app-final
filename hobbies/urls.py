from django.urls import path
from . import views

app_name = 'hobbies'


urlpatterns = [
    path('', views.index, name='index'),
]