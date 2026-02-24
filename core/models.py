from django.db import models

class Profile(models.Model):
    name = models.CharField(max_length=100)
    introduction = models.TextField()

    def __str__(self):
        return self.name