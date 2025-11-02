from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status , generics
from custome.tasks import generate_mockups
from celery.result import AsyncResult
from custome.models import Mockup
from custome.serializers import MockupSerializer
from rest_framework.filters import SearchFilter
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated



class GenerateMockupView(APIView):
    permission_classes = [IsAuthenticated]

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




class TaskStatusView(APIView):
    def get(self, request, task_id):
        result = AsyncResult(task_id)
        mockups = Mockup.objects.filter(task_id=task_id)

        if result.status == 'SUCCESS':
            data = [{
                'image_url': request.build_absolute_uri(m.image.url),
                'created_at': m.created_at
            } for m in mockups]
        else:
            data = []

        return Response({
            'task_id': task_id,
            'status': result.status,
            'results': data
        })




class MockupListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    
    queryset = Mockup.objects.all().order_by('-created_at')
    serializer_class = MockupSerializer
    filter_backends = [SearchFilter]
    search_fields = ['text', 'shirt_color']
    pagination_class = PageNumberPagination
