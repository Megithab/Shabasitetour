from django.db import models
from django.db import models

class Destination(models.Model):
    name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    region = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='destinations/', blank=True, null=True)  # <-- this allows images
    is_unesco = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class Destination(models.Model):
    TYPE_CHOICES = [
        ('traditional', 'Traditional/Heritage'),
        ('modern', 'Modern/Urban'),
        ('natural', 'Natural/Landscape'),
    ]
    
    name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    region = models.CharField(max_length=100)
    destination_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    description = models.TextField()
    is_unesco = models.BooleanField(default=False)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    image = models.ImageField(upload_to='destinations/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name}, {self.city}"