from django.db import models

# Create your models here.


# mobile:name,brand,price,specs,net_work

class Mobile(models.Model):

    name = models.CharField(max_length=200)

    brand = models.CharField(max_length=200)

    price = models.PositiveIntegerField()

    specs = models.TextField()

    net_work = models.CharField(max_length=200)

    def __str__(self):
        
        return self.name
    


