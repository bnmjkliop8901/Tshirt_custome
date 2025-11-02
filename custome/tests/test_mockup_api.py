import pytest
from rest_framework.test import APIClient
from django.contrib.auth.models import User

@pytest.mark.django_db
def test_generate_mockup_authenticated():
    user = User.objects.create_user(username='testuser', password='testpass')
    client = APIClient()
    response = client.post('/api/token/', {'username': 'testuser', 'password': 'testpass'}, format='json')
    token = response.data['access']
    client.credentials(HTTP_AUTHORIZATION='Bearer ' + token)

    payload = {
        "text": "سلام تست",
        "font": "Vazir-Light",
        "text_color": "#000000",
        "shirt_color": ["white", "black"]
    }

    response = client.post('/api/v1/mockups/generate/', payload, format='json')
    assert response.status_code == 202
    assert 'task_id' in response.data
