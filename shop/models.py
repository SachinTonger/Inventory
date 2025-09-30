from django.db import models

# Create your models here.
class Product(models.Model):
    name           = models.CharField(max_length=50)
    description    = models.TextField(max_length=250)
    price          = models.IntegerField()
    stock          = models.IntegerField()
    created_at     = models.TimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name