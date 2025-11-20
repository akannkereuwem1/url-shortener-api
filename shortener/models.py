from django.db import models
from django.core.exceptions import ValidationError
import string
import random

# Create your models here.

# url, short_code, created_at, updated_at, access_count

class URL(models.Model):
    url = models.URLField(max_length=2000)
    short_code = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    access_count = models.IntegerField(default=0)

    def clean(self):
        """Validate URL format"""
        if not self.url.startswith(('http://', 'https://')):
            raise ValidationError("URL must start with http:// or https://")
        if len(self.url) < 10:
            raise ValidationError("URL is too short")

    def save(self, *args, **kwargs):
        """Generate short code if not provided"""
        if not self.short_code:
            self.short_code = self.generate_short_code()
        self.full_clean()
        super().save(*args, **kwargs)

    @staticmethod
    def generate_short_code(length=6):
        """Generate random short code"""
        characters = string.ascii_letters + string.digits
        return ''.join(random.choice(characters) for _ in range(length))

    def __str__(self):
        return f"{self.short_code} -> {self.url}"