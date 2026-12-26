
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('pgs/', views.pg_list, name='pg_list'),
    path('pg/<int:pk>/', views.pg_detail, name='pg_detail'),
]
