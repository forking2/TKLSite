from django.db import models
from django.db.models.functions import Now


class News(models.Model):
    title = models.CharField(max_length=100, verbose_name="Title")
    content = models.CharField(max_length=1024, verbose_name="Content")
    published_at = models.DateField(verbose_name="Date of publish", db_default=Now())

    class Meta:
        verbose_name = "News"
        verbose_name_plural = "News"

    def __str__(self):
        return f"{self.title}"

class NewsImage(models.Model):
    news = models.ForeignKey(
        News,
        on_delete=models.CASCADE,
        related_name='newsImages',
        verbose_name="News Images",
    )
    image_path = models.ImageField(upload_to="media/news/images", verbose_name="News Image Path")



