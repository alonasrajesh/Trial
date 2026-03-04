from django.db import models

# Create your models here.
class Mobile(models.Model):
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    desc = models.CharField(max_length=200)
    price = models.CharField(max_length=10)
    img = models.ImageField(upload_to='Images/')

    def __str__(self):
        return self.brand