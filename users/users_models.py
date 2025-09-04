from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    bio = models.TextField(blank=True)
    role = models.CharField(max_length=20, choices=[('author', 'نویسنده'), ('reader', 'خواننده')], default='reader')

    def __str__(self):
        return self.username