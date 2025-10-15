from django.db import models

# Create your models here.

# class UserProfile(models.Model):
#     image = models.FileField(upload_to = "images")
#     # Remember it is a bad practice to store images in a database. It bloats the database, makes it slow and the database simply is no file storage.
#     # Instead files should be saved on hard drives.


# We are using imagefield here
class UserProfile(models.Model):
    image = models.ImageField(upload_to = "images")
    

