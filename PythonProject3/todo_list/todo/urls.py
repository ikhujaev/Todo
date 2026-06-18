from django.urls import path
from .views import *
urlpatterns = [
    path('',task_list,name='task_list'),
    path('edit/<int:pk>',edit_task,name='edit_task'),
    path('delete/<int:pk>',delete_task,name='delete_task'),
]