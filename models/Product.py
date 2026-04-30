from django.db import models


class Product(models.Model):
    product_code = models.AutoField(
        primary_key=True,
        db_column='ProductCode',
        verbose_name='Код продукта'
    )
    name = models.TextField(
        db_column='Name',
        verbose_name='Название'
    )

    class Meta:
        db_table = 'Products'
        managed = False
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'
        app_label = 'catalog'

    def __str__(self):
        return self.name
