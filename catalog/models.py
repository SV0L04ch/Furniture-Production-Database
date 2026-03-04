from django.db import models

class Material(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название')
    cost = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Стоимость')

    class Meta:
        verbose_name = 'Материал'
        verbose_name_plural = 'Материалы'

    def __str__(self):
        return self.name


class OperationRef(models.Model):
    hour_cost = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Стоимость часа')
    hour_count = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Количество часов')

    class Meta:
        verbose_name = 'Операция'
        verbose_name_plural = 'Операции'

    def __str__(self):
        return f'Операция #{self.id}'


class Accessory(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название')
    cost = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Стоимость')

    class Meta:
        verbose_name = 'Комплектующее'
        verbose_name_plural = 'Комплектующие'

    def __str__(self):
        return self.name