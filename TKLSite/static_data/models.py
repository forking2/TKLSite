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

class Staff(models.Model):
    full_name = models.CharField(max_length=100,verbose_name="Staff's Full Name")
    position = models.CharField(max_length=100,verbose_name="Staff's Position")
    bio = models.TextField(blank = True, verbose_name="Staff's Bio")
    photo = models.ImageField(upload_to="media/staff/images", verbose_name="Staff's Photo")


    class Meta:
        verbose_name = "staff"
        verbose_name_plural = "staffs"
        ordering = ["full_name"]

    def __str__(self):
        return f"{self.full_name}"

class News(models.Model):
    title = models.CharField(max_length=100,verbose_name="News Title")
    content = models.TextField(verbose_name="News Content")
    image = models.ImageField(upload_to="media/news/images", verbose_name="News Image")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="News Created at")

#Якщо прив'язка до Project не потрібна то це поле забрати
    project = models.ForeignKey(
        'Project',
        on_delete = models.CASCADE,
        related_name='news',
        blank = True,
        null = True,
        verbose_name = "News",
    )

    class Meta:
        verbose_name = "News"
        verbose_name_plural = "News"

    def __str__(self):
        return f"{self.title}"