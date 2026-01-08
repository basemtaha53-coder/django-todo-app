from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('all/', views.TodoListView.as_view(), name='all_todos'),
    path('add/', views.Todocreateview.as_view(), name='add_todo'),
    path('todo/<int:pk>/', views.TodoDetailView.as_view(), name='todo_detail'),
    path('edit/<int:pk>/', views.TodoUpdate.as_view(), name='update_todo'),
    path('delete/<int:pk>/', views.TodoDelete.as_view(), name='delete_todo'),
]
