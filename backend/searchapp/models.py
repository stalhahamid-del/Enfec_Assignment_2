from django.db import models
from pgvector.django import VectorField


class Document(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    embedding = VectorField(dimensions=384, null=True, blank=True)

    def __str__(self):
        return self.title