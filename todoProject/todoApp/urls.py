from django.urls import path
from . import views

urlpatterns = [
  path('', views.index, name='index'),
  path('task_form/', views.task_create_view, name='task_form'),
  path('task_list/', views.task_list_view, name='task_list'),
  path('task_update/<int:task_id>', views.task_update_view, name='task_update'),
  path('task_delete/<int:task_id>', views.task_delete_view, name='task_delete'),
  path('task_complete/<int:task_id>', views.task_complete_view, name='task_complete'),
]