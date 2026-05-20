from django.urls import path
from . import views
from django.contrib import admin
from .views import home, register, login_user, logout_user

urlpatterns = [
    path('home', views.home, name='home'),
    path('', views.register, name='register'),
    path('login/', views.login_user, name='login_user'),
    path('logout/', views.logout_user, name='logout_user'),
]