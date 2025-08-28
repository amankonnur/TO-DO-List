from django.urls import path
from todoapp import views

urlpatterns = [
    path('',views.TaskListView.as_view(),name='task_list'),
    path('addtask/',views.TaskCreateView.as_view(),name='addtask'),
    path('updatetask/<int:pk>/',views.TaskUpdateView.as_view(),name='updatetask'),
    path('deletetask/<int:pk>/',views.TaskDeleteView.as_view(),name='deletetask')
]