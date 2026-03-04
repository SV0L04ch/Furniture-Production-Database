from django.db import models
from catalog.models import Accessory, Material, OperationRef


class TechnicalProcess(models.Model):
    accessory = models.OneToOneField(
        Accessory,
        on_delete=models.CASCADE,
        related_name='technical_process',
        verbose_name='Комплектующее'
    )
    materials = models.ManyToManyField(
        Material,
        through='ProcessMaterial',
        related_name='processes',
        verbose_name='Материалы'
    )
    operations = models.ManyToManyField(
        OperationRef,
        through='ProcessOperation',
        related_name='processes',
        verbose_name='Операции'
    )

    class Meta:
        verbose_name = 'Технологический процесс'
        verbose_name_plural = 'Технологические процессы'

    def __str__(self):
        return f'Процесс для {self.accessory.name}'


class ProcessMaterial(models.Model):
    process = models.ForeignKey(TechnicalProcess, on_delete=models.CASCADE, verbose_name='Процесс')
    material = models.ForeignKey(Material, on_delete=models.CASCADE, verbose_name='Материал')
    material_count = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Количество')

    class Meta:
        verbose_name = 'Материал процесса'
        verbose_name_plural = 'Материалы процессов'
        unique_together = ('process', 'material')


class ProcessOperation(models.Model):
    process = models.ForeignKey(TechnicalProcess, on_delete=models.CASCADE, verbose_name='Процесс')
    operation = models.ForeignKey(OperationRef, on_delete=models.CASCADE, verbose_name='Операция')

    class Meta:
        verbose_name = 'Операция процесса'
        verbose_name_plural = 'Операции процессов'
        unique_together = ('process', 'operation')


class Product(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название продукта')
    accessories = models.ManyToManyField(
        Accessory,
        through='ProductComponent',
        related_name='products',
        verbose_name='Комплектующие'
    )

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'

    def __str__(self):
        return self.name


class ProductComponent(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name='Продукт')
    accessory = models.ForeignKey(Accessory, on_delete=models.CASCADE, verbose_name='Комплектующее')
    count = models.PositiveIntegerField(default=1, verbose_name='Количество')

    class Meta:
        verbose_name = 'Состав продукта'
        verbose_name_plural = 'Составы продуктов'
        unique_together = ('product', 'accessory')


class ProductForSale(models.Model):
    product = models.OneToOneField(Product, on_delete=models.CASCADE, verbose_name='Продукт')
    name = models.CharField(max_length=100, verbose_name='Название для продажи')
    cost = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')

    class Meta:
        verbose_name = 'Продукт для продажи'
        verbose_name_plural = 'Продукты для продажи'

    def __str__(self):
        return self.name