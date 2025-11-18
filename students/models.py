from django.db import models
from cloudinary.models import CloudinaryField

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    profile_image = CloudinaryField('')

    def __str__(self):
        return self.name
