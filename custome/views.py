from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .tasks import generate_mockups

class GenerateMockupView(APIView):
    def post(self, request):
        text = request.data.get('text', 'Hello World')
        font = request.data.get('font', 'arial')
        text_color = request.data.get('text_color', '#000000')
        shirt_colors = request.data.get('shirt_color', ['white', 'black', 'blue', 'red'])

        task = generate_mockups.delay(text, font, text_color, shirt_colors)

        return Response({
            'task_id': task.id,
            'status': 'PENDING',
            'message': 'Starting ...'
        }, status=status.HTTP_202_ACCEPTED)
