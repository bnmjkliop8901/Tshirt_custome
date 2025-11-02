from celery import shared_task
from PIL import Image, ImageDraw, ImageFont
from django.conf import settings
from .models import Mockup
import os
import uuid

@shared_task(bind=True)
def generate_mockups(self, text, font, text_color, shirt_colors):
    results = []
    for color in shirt_colors:
        try:

            base_path = os.path.join(settings.BASE_DIR, 'custome', 'assets', f'{color}.png')
            img = Image.open(base_path).convert("RGBA")


            draw = ImageDraw.Draw(img)
            font_path = os.path.join(settings.BASE_DIR, 'custome', 'fonts', f'{font}.ttf')
            try:
                font_obj = ImageFont.truetype(font_path, size=40)
            except:
                font_obj = ImageFont.load_default()

            draw.text((50, 50), text, font=font_obj, fill=text_color)


            filename = f"{uuid.uuid4()}.png"
            save_path = os.path.join(settings.MEDIA_ROOT, 'mockups', filename)
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            img.save(save_path)


            mockup = Mockup.objects.create(
                text=text,
                font=font,
                text_color=text_color,
                shirt_color=color,
                image=f'mockups/{filename}',
                task_id=self.request.id
            )

            results.append({
                'image_url': f'/media/mockups/{filename}',
                'created_at': str(mockup.created_at)
            })

        except Exception as e:
            results.append({'error': str(e), 'shirt_color': color})

    return results
