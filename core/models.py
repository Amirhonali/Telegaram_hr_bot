# Create your models here.
from django.db import models

# Create your models here.

class Korzinka(models.Model):
    about_us = models.TextField()
    image = models.ImageField(upload_to="images/")
    link_text =models.CharField(max_length=255, blank=True)
    link = models.CharField(max_length=255, blank=True)
    def __str__(self):
        return self.about_us[0:20]

class KorzinkaButtons(models.Model):
    btn = models.CharField(max_length=100)
    def __str__(self):
        return self.btn

class Dept(models.Model):
    title = models.CharField(max_length=100)
    def __str__(self):
        return self.title

class City(models.Model):
    dept = models.ForeignKey(Dept, on_delete=models.CASCADE)
    city = models.CharField(max_length=100)
    def __str__(self):
        return self.city

class Branch(models.Model):
    title = models.CharField(max_length=100)
    def __str__(self):
        return self.title


class Vacancy(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    cities = models.ManyToManyField(City, blank=True)
    departments = models.ManyToManyField(Dept, blank=True)
    branches = models.ManyToManyField(Branch, blank=True)

    def __str__(self):
        return self.title

class Step(models.Model):
    choices = [
        ("cities", "cities"),
        ("depts", "depts"),
    ]
    step = models.CharField(max_length=100)
    message = models.TextField(blank=True, null=True)
    menu = models.CharField(max_length=255, blank=True, null=True)
    next_step = models.ForeignKey("self", on_delete=models.SET_NULL, null=True, blank=True, related_name="previous_steps")
    def __str__(self):
        return self.step


class User(models.Model):
    fio = models.CharField(max_length=255)
    bdate = models.CharField(max_length=255)
    address = models.CharField(max_length=255)
    phone = models.CharField(max_length=255)
    gender = models.CharField(max_length=10)
    isMarried = models.CharField(max_length=20)
    isStudent = models.CharField(max_length=10)
    eduType = models.CharField(max_length=100)
    uniTitle = models.CharField(max_length=100)
    year = models.CharField(max_length=100)
    degree = models.CharField(max_length=100)
    experience = models.TextField()
    ru = models.CharField(max_length=100)
    uz = models.CharField(max_length=100)
    en = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='images/')