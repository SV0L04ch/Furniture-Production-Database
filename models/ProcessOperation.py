from django.db import models

from models.OperationRef import OperationRef
from models.TechnicalProcess import TechnicalProcess


class ProcessOperation(models.Model):
    process = models.ForeignKey(
        TechnicalProcess,
        on_delete=models.CASCADE,
        db_column='ProcessNumber',
        verbose_name='Процесс'
    )
    operation = models.ForeignKey(
        OperationRef,
        on_delete=models.CASCADE,
        db_column='OperationNumber',
        verbose_name='Операция'
    )

    class Meta:
        db_table = 'ProcessOperations'
        managed = False
        verbose_name = 'Операция процесса'
        verbose_name_plural = 'Операции процессов'
        unique_together = (('process', 'operation'),)
        app_label = 'catalog'

    def __str__(self):
        return f'Операция №{self.operation.operation_number} для процесса №{self.process.process_number}'
