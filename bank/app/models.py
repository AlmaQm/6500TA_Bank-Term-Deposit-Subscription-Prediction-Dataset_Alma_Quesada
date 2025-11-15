from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
# Create your models here.
from django.contrib.auth.models import User
YES_NO_CHOICES = [
    ('yes', 'Sí'),
    ('no', 'No'),
]

class ProfileUser(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    def __str__(self):
        return f"Perfil de {self.user.username}"

class Job(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Marital(models.Model):
    status = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.status


class Education(models.Model):
    level = models.CharField(max_length=30)

    def __str__(self):
        return self.level


class Poutcome(models.Model):
    result = models.CharField(max_length=20)

    def __str__(self):
        return self.result


class Client(models.Model):
    age = models.IntegerField()
    balance = models.DecimalField(max_digits=10, decimal_places=2)
    contact = models.CharField(max_length=15, unique=True)
    default = models.CharField(max_length=10)
    housing = models.CharField(max_length=10)
    loan = models.CharField(
        max_length=3,
        choices=YES_NO_CHOICES, #para que aparezca la opción de s/n
        default='no')
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    marital = models.ForeignKey(Marital, on_delete=models.CASCADE)
    education = models.ForeignKey(Education, on_delete=models.CASCADE)
    poutcome = models.ForeignKey(Poutcome, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"Client {self.id} - job: {self.job.name}"
