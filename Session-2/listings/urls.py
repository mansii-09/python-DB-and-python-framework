from django.urls import path
from .import views

urlpatterns = [
    path('pgs/', views.pg_list, name='pg_list'),
    path('pg/<int:pg_id>/', views.pg_detail, name='pg_details'),
]