from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='student-list'), path('add/', views.student_create, name='student-add'),
    path('<int:pk>/edit/', views.student_update, name='student-edit'), path('<int:pk>/delete/', views.student_delete, name='student-delete'),
]
