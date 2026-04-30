from django.db import models


class Material(models.Model):
    material_code = models.AutoField(
        primary_key=True,
        db_column='MaterialCode',
        verbose_name='Код материала'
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
        db_table = 'Materials'
        managed = False
        verbose_name = 'Материал'
        verbose_name_plural = 'Материалы'
        app_label = 'catalog'

    def __str__(self):
        return f'{self.name} (код {self.material_code})'
