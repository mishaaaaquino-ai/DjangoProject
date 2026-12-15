from django.urls import path
from . import views

urlpatterns = [
    path('', views.teacher_list, name='teacher-list'), path('add/', views.teacher_create, name='teacher-add'),
    path('<int:pk>/edit/', views.teacher_update, name='teacher-edit'), path('<int:pk>/delete/', views.teacher_delete, name='teacher-delete'),
]
