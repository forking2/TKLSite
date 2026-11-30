from django.db import models

# Create your models here.
class GalleryPhoto(models.Model):
    group_name = models.CharField(max_length=100,verbose_name="Image Group Name")
    image = models.ImageField(upload_to="media/gallery/images", verbose_name="Image Path")
class GalleryVideo(models.Model):
    group_name = models.CharField(max_length=100,verbose_name="Video Group Name")
    video = models.FileField(upload_to="media/gallery/videos", verbose_name="Video Path")