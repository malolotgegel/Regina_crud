from django.db import models

class Message(models.Model):
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    projects = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
