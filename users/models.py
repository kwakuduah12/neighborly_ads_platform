from email.policy import default
from pyexpat import model
from random import choices
from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Admin"
        ADVERTISER = "ADVERTISER", "Advertiser"
    
    role = models.CharField(
        max_length = 20,
        choices = Role.choices,
        default = Role.ADVERTISER
    )

    def __str__(self):
        return f"{self.username} ({self.role})"