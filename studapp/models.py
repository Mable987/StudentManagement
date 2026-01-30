from django.db import models

# Create your models here.
class StudentDb(models.Model):
    StudId = models.AutoField(primary_key=True)
    Name = models.CharField(max_length=100,null=True,blank=True)
    Place = models.CharField(max_length=100,null=True,blank=True)
    Course = models.CharField(max_length=100,null=True,blank=True)
    Mobile = models.IntegerField(null=True,blank=True)