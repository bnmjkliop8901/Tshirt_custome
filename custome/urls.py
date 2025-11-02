from django.urls import path
from custome.views import GenerateMockupView , TaskStatusView , MockupListView
from drf_yasg.views import get_schema_view
from drf_yasg import openapi



schema_view = get_schema_view(
    openapi.Info(
        title="Customic API",
        default_version='v1',
        description="API's !",
    ),
    public=True,
)

urlpatterns = [
    path('api/v1/mockups/generate/', GenerateMockupView.as_view(), name='generate-mockup'),
    path('api/v1/tasks/<str:task_id>/', TaskStatusView.as_view(), name='task-status'),
    path('api/mockups/', MockupListView.as_view(), name='mockup-list'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='customic-swagger'),
]


