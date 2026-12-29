from django.urls import path
from . import views

urlpatterns = [
    path('', views.all_advertisements, name='all_advertisements'),
    path('active/', views.active_advertisements, name='active_advertisements'),
]