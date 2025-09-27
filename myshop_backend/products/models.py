from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    created_by = models.ForeignKey(User,on_delete=models.CASCADE)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    image = models.ImageField(upload_to="products_images",null=True)
    price = models.DecimalField(max_digits=10,decimal_places=2,null=True,blank=True)
    
    def __str__(self):
        return f"{self.name} + {self.created_by.username}"