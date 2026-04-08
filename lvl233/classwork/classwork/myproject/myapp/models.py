from django.db import models

# Create your models here.
class products(models.Model):
    title = models.CharField(max_length=40)
    desc = models.CharField(max_length=200)
    amount = models.CharField(default=0)
    price = models.IntegerField(default=0)
    quality = models.CharField(max_length=20)
    country = models.CharField(max_length=30)
    