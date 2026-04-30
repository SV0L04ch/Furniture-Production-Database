from django.db import models

from models.TechnicalProcess import TechnicalProcess
from models.Material import Material


class ProcessMaterial(models.Model):
    process = models.ForeignKey(
        TechnicalProcess,
        on_delete=models.CASCADE,
        db_column='ProcessNumber',
        verbose_name='Процесс'
    )
    material = models.ForeignKey(
        Material,
        on_delete=models.CASCADE,
        db_column='MaterialCode',
        verbose_name='Материал'
    )
    material_count = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        db_column='MaterialCount',
        verbose_name='Количество материала'
    )

    class Meta:
        db_table = 'ProcessMaterials'
        managed = False
        verbose_name = 'Материал процесса'
        verbose_name_plural = 'Материалы процессов'
        unique_together = (('process', 'material'),)
        app_label = 'catalog'

    def __str__(self):
        return f'{self.material.name} – {self.material_count} ед.'
