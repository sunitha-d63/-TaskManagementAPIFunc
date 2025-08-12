from django.urls import path
from .views import TaskListCreateAPIView, TaskDetailAPIView, mark_task_completed

urlpatterns = [
    path("tasks/", TaskListCreateAPIView.as_view(), name="task-list-create"),
    path("tasks/<int:pk>/", TaskDetailAPIView.as_view(), name="task-detail"),
    path("tasks/<int:pk>/complete/", mark_task_completed, name="task-complete"),
]
