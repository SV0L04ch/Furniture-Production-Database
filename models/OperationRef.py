from django.db import models


class OperationRef(models.Model):
    operation_number = models.AutoField(
        primary_key=True,
        db_column='OperationNumber',
        verbose_name='Номер операции'
    )
    hour_cost = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        db_column='HourCost',
        verbose_name='Стоимость часа'
    )
    hour_count = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        db_column='HourCount',
        verbose_name='Количество часов'
    )

    class Meta:
        db_table = 'OperationRef'
        managed = False
        verbose_name = 'Операция'
        verbose_name_plural = 'Операции'
        app_label = 'catalog'

    def __str__(self):
        return f'Операция №{self.operation_number} ({self.hour_count} ч)'
