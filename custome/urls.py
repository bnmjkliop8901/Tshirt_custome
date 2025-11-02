from django.urls import path
from custome.views import GenerateMockupView , TaskStatusView , MockupListView

urlpatterns = [
    path('api/v1/mockups/generate/', GenerateMockupView.as_view(), name='generate-mockup'),
    path('api/v1/tasks/<str:task_id>/', TaskStatusView.as_view(), name='task-status'),
    path('api/mockups/', MockupListView.as_view(), name='mockup-list'),
]

