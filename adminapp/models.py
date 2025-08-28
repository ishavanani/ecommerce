from django.db import models

# Create your models here.
class register(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    password = models.CharField(max_length=100)

class addcategoryM(models.Model):
    image = models.ImageField(upload_to='category_images/', null=True)
    category = models.CharField(max_length=200)

class SubCategoryM(models.Model):
    category = models.ForeignKey('addcategoryM', on_delete=models.CASCADE)
    subcategory_name = models.CharField(max_length=200, null=True, blank=True)
    image = models.ImageField(upload_to='subcategory_images/', null=True, blank=True)

    def __str__(self):
        return f"{self.subcategory_name} ({self.category.category})"
    
class addplantM(models.Model):
    image = models.ImageField(upload_to='plant_images/', null=True, blank=True)
    pname = models.CharField(max_length=200)
    pprice = models.FloatField()
