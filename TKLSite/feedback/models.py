from django.core.exceptions import ValidationError
from django.db import models
import re
class Feedback(models.Model):
    name = models.CharField(verbose_name="User Feedback Name", max_length=100)
    email = models.CharField(verbose_name="User Feedback Email", max_length=100)
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    if not re.fullmatch(pattern, email):
        raise ValidationError("Email address is not valid")

    phoneNumber = models.CharField(verbose_name="User Feedback Phone Number", max_length=13)
    pattern = r"^(\+380|380|0)\d{9}$"
    if not re.fullmatch(pattern, phoneNumber):
        raise ValidationError("Phone Number is not valid")

    theme = models.CharField(verbose_name="Feedback Theme", max_length=200)
    message = models.CharField(verbose_name="Feedback Message", max_length=2000)

