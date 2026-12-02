from django.db import models

class Project(models.Model):
    name = models.CharField(max_length=100,verbose_name="Project Name")
    content = models.TextField(verbose_name="Project Content", max_length=2000)

class ProjectImage(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='projectImages',
        verbose_name="Project Images",
    )
    image_path = models.ImageField(upload_to="media/project/images", verbose_name="Project Image Path")