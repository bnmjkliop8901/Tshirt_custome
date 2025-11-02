from celery import Celery
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Tshirt_custome.settings')
app = Celery('Tshirt_custome')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
