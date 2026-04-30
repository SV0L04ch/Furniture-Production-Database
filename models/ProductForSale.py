from django.db import models

from models.Product import Product


class ProductForSale(models.Model):
    product_code = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        primary_key=True,
        db_column='ProductCode',
        verbose_name='Продукт'
    )
    name = models.TextField(
        db_column='Name',
        verbose_name='Название'
    )
    cost = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        db_column='Cost',
        verbose_name='Цена продажи'
    )

    class Meta:
        db_table = 'ProductsForSale'
        managed = False
        verbose_name = 'Продукт для продажи'
        verbose_name_plural = 'Продукты для продажи'
        app_label = 'catalog'

    def __str__(self):
        return f'{self.name} – {self.cost} руб.'
