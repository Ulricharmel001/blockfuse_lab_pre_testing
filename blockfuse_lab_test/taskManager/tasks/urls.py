from .views import task_list, task_detail, task_create, task_update
from django.urls import path
urlpatterns = [
    path('', task_list, name='task_list'),
    path('<int:task_id>/', task_detail, name='task_detail'),
    path('create/', task_create, name='task_create'),
    path('<int:task_id>/update/', task_update, name='task_update'),
]