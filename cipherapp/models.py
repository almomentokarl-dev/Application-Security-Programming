from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    login_attempts = models.IntegerField(default=0)
    is_blocked = models.BooleanField(default=False)