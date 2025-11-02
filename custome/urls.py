from django.urls import path
from custome.views import GenerateMockupView

urlpatterns = [
    path('api/v1/mockups/generate/', GenerateMockupView.as_view(), name='generate-mockup'),
]
