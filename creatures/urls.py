from django.urls import path

from . import views

app_name = 'creatures'

urlpatterns = [
    path('', views.temporary_home, name='home'),
]