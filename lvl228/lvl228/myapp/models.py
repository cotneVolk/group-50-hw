from django.db import models

class GOA(models.Model):
    name = models.CharField(max_length=100)
    highest_role = models.CharField(max_length=100)