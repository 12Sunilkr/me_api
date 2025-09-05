from django.db import models

class Profile(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    summary = models.TextField()
    github = models.URLField(blank=True, null=True)
    linkedin = models.URLField(blank=True, null=True)
    portfolio = models.URLField(blank=True, null=True)

class Skill(models.Model):
    name = models.CharField(max_length=50)
    level = models.IntegerField(default=1)  # 1–5
    category = models.CharField(max_length=50)

class Education(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE)
    degree = models.CharField(max_length=100)
    institute = models.CharField(max_length=150)
    start_year = models.IntegerField()
    end_year = models.IntegerField()
    cgpa = models.FloatField(null=True, blank=True)

class Project(models.Model):
    title = models.CharField(max_length=100)
    year = models.IntegerField()
    description = models.TextField()
    tech_stack = models.JSONField(default=list)
    links = models.JSONField(default=list)

class Work(models.Model):
    title = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    responsibilities = models.JSONField(default=list)
