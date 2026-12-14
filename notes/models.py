from django.core.validators import MaxLengthValidator, MinLengthValidator
from django.db import models

class Note(models.Model):
    title = models.CharField(max_length=120, validators=[MinLengthValidator(1)])
    content = models.TextField(validators=[MaxLengthValidator(10000)])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at", "id"]

    def __str__(self):
        return self.title
