from django.db import models

class Mockup(models.Model):
    text = models.CharField(max_length=255)
    font = models.CharField(max_length=100, default='arial')
    text_color = models.CharField(max_length=7, default='#000000')
    shirt_color = models.CharField(max_length=20)
    image = models.ImageField(upload_to='mockups/')
    created_at = models.DateTimeField(auto_now_add=True)
    task_id = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.text} on {self.shirt_color} shirt"
