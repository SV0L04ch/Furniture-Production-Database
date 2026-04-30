from django.db import models
from models.Accessory import Accessory


class TechnicalProcess(models.Model):
    process_number = models.AutoField(
        primary_key=True,
        db_column='ProcessNumber',
        verbose_name='Номер процесса'
    )
    accessory = models.OneToOneField(
        Accessory,
        on_delete=models.CASCADE,
        db_column='ComponentCode',
        related_name='technical_process',
        verbose_name='Комплектующее'
    )

    class Meta:
        db_table = 'TechnicalProcess'
        managed = False
        verbose_name = 'Технологический процесс'
        verbose_name_plural = 'Технологические процессы'
        app_label = 'catalog'

    def __str__(self):
        return f'Процесс для {self.accessory.name}'
