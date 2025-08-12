from django.urls import path
from . import views

urlpatterns = [
     path('', views.home, name='hello'),
     path('about/', views.about, name='about'),
     path('students/', views.StudentsList, name='students_list'),
     path('add_pet/', views.add_pet, name='add_pet'),
     path('pet_list/', views.pet_list, name='pet_list'),
     path('api/add_book/', views.add_book, name='add_book'),
     path('api/book/<int:pk>/', views.book_list, name='book_list'),
]