from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=255)
    category = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Supplier(models.Model):
    name = models.CharField(max_length=255)
    lead_time = models.IntegerField()

    def __str__(self):
        return self.name


class Inventory(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    stock_quantity = models.IntegerField()

    def __str__(self):
        return f"{self.product.name} - {self.stock_quantity}"


class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    order_date = models.DateField()
    delivered_on_time = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.product.name} - {self.quantity}"


# class SalesData(models.Model):
#     order_id = models.IntegerField()
#     product_name = models.CharField(max_length=255)
#     category_name = models.CharField(max_length=255)
#     quantity = models.IntegerField()
#     sales = models.FloatField()
#     delivery_status = models.CharField(max_length=100)
#     late_delivery_risk = models.IntegerField()
#     shipping_real_days = models.IntegerField()
#     shipping_scheduled_days = models.IntegerField()
#     order_date = models.DateTimeField()

#     def __str__(self):
#         return f"{self.product_name} - {self.sales}"
class SalesData(models.Model):
    order_id = models.IntegerField()
    order_date = models.DateTimeField(null=True, blank=True)
    product_name = models.CharField(max_length=255)
    category_name = models.CharField(max_length=255)
    quantity = models.IntegerField()
    sales = models.FloatField()
    delivery_status = models.CharField(max_length=100)
    late_delivery_risk = models.IntegerField()
    shipping_real_days = models.IntegerField()
    shipping_scheduled_days = models.IntegerField()

    def __str__(self):
        return self.product_name