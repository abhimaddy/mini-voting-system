from django.db import models

# Create your models here.
class Candidate(models.Model):
    voter_id = models.CharField(max_length=10)
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    house_no = models.IntegerField()
    address = models.TextField()