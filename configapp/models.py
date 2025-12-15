from django.db import models

# class Movie(models.Model):
#     name=models.CharField(max_length=150)
#     year=models.IntegerField()
#     photo=models.ImageField(upload_to='photos/%Y/%m/%d/', null=True, blank=True)
#     genre=models.CharField(max_length=50)
#     actor=models.ManyToManyField('Actor')
#
#
#     def __str__(self):
#         return self.name
#
#
# class Actor(models.Model):
#     name = models.CharField(max_length=150)
#     birth_date = models.DateField(null=True, blank=True)
#
#
#     def __str__(self):
#         return self.name

class Category(models.Model):
    name=models.CharField(max_length=150)
    description=models.CharField(max_length=50)
    picture=models.ImageField(upload_to='photos/%Y/%m/%d/', null=True, blank=True)

    def __str__(self):
        return self.name



class Supplier(models.Model):
    company_name = models.CharField(max_length=150)
    contact_name = models.CharField(max_length=100, blank=True, null=True)
    contact_title = models.CharField(max_length=100, blank=True, null=True)

    address = models.CharField(max_length=200, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    region = models.CharField(max_length=100, blank=True, null=True)
    postal_code = models.CharField(max_length=20, blank=True, null=True)
    country = models.CharField(max_length=100, blank=True, null=True)

    phone = models.CharField(max_length=30, blank=True, null=True)
    fax = models.CharField(max_length=30, blank=True, null=True)
    homepage = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.company_name


class Product(models.Model):
    name=models.CharField(max_length=150)
    supplier=models.ForeignKey(Supplier, on_delete=models.CASCADE)
    category=models.ForeignKey(Category, on_delete=models.CASCADE)
    quantity_per_unit = models.CharField(max_length=100)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    units_in_stock = models.IntegerField()
    units_on_order = models.IntegerField(default=0)
    reorder_level = models.IntegerField(default=0)
    discontinued = models.BooleanField(default=False)

    def __str__(self):
        return self.name
