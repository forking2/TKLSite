from django.db import models

class Teacher(models.Model):
    name = models.CharField(max_length=100, verbose_name="Teacher PIB")
    description = models.CharField(max_length= 300,verbose_name="Teacher Description")
    image_path = models.ImageField(upload_to="media/staff/images", verbose_name="Teacher Image Path")

    class Meta:
        verbose_name = "staff"
        verbose_name_plural = "staffs"
        ordering = ["full_name"]

    def __str__(self):
        return f"{self.full_name}"