from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image_url = models.URLField(default="https://via.placeholder.com/150") # 方便測試

    def __str__(self):
        return self.name