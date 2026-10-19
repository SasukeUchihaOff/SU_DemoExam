# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Category(models.Model):
    category = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'category'

    def __str__(self):
        return self.category


class Factory(models.Model):
    factory = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'factory'

    def __str__(self):
        return self.factory


class OrderPositions(models.Model):
    order = models.ForeignKey('Orders', models.DO_NOTHING)
    product = models.ForeignKey('Products', models.DO_NOTHING)
    size = models.ForeignKey('Sizes', models.DO_NOTHING)
    count = models.IntegerField(blank=True, null=True)
    price_per_unit = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'order_positions'


class Orders(models.Model):
    order_date = models.TextField(blank=True, null=True)
    user = models.ForeignKey('Users', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'orders'


class Products(models.Model):
    category = models.ForeignKey(Category, models.DO_NOTHING)
    subcategory = models.ForeignKey('Subcategory', models.DO_NOTHING)
    img = models.TextField(blank=True, null=True)
    name = models.TextField()
    factory = models.ForeignKey(Factory, models.DO_NOTHING)
    description = models.TextField(blank=True, null=True)
    components = models.TextField(blank=True, null=True)
    price = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'products'


class Roles(models.Model):
    role = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'roles'


class Sizes(models.Model):
    size = models.FloatField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'sizes'


class StockItems(models.Model):
    product = models.ForeignKey(Products, models.DO_NOTHING)
    size = models.ForeignKey(Sizes, models.DO_NOTHING)
    available_count = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'stock_items'


class Subcategory(models.Model):
    subcategory = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'subcategory'


class Users(models.Model):
    second_name = models.TextField(blank=True, null=True)
    first_name = models.TextField(blank=True, null=True)
    last_name = models.TextField(blank=True, null=True)
    login = models.TextField(blank=True, null=True)
    role = models.ForeignKey(Roles, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'users'
