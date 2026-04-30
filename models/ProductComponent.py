from django.db import models

from models.Product import Product
from models.Accessory import Accessory


class ProductComponent(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        db_column='ProductCode',
        verbose_name='Продукт'
    )
    accessory = models.ForeignKey(
        Accessory,
        on_delete=models.CASCADE,
        db_column='ComponentCode',
        verbose_name='Комплектующее'
    )
    count = models.PositiveIntegerField(
        db_column='Count',
        default=1,
        verbose_name='Количество'
    )

    class Meta:
        db_table = 'ProductComponents'
        managed = False
        verbose_name = 'Состав продукта'
        verbose_name_plural = 'Составы продуктов'
        unique_together = (('product', 'accessory'),)
        app_label = 'catalog'

    def __str__(self):
        return f'{self.product.name} → {self.accessory.name} x{self.count}'
