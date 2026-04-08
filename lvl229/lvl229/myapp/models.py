from django.db import models

class GOA(models.Model):
    name = models.CharField(max_length=100)
    highest_role = models.CharField(max_length=100)

class mentors(models.Model):
    mentor_name = models.CharField(max_length=100)
    mentor_surname = models.CharField(max_length=100)