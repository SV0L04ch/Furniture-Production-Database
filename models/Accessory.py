from django.db import models


class Accessory(models.Model):
    component_code = models.AutoField(
        primary_key=True,
        db_column='ComponentCode',
        verbose_name='Код комплектующего'
    )
    name = models.TextField(
        db_column='Name',
        verbose_name='Название'
    )
    cost = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        db_column='Cost',
        verbose_name='Стоимость'
    )

    class Meta:
        db_table = 'Accessories'
        managed = False
        verbose_name = 'Комплектующее'
        verbose_name_plural = 'Комплектующие'
        app_label = 'catalog'

    def __str__(self):
        return f'{self.name}'
