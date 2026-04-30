import django_tables2 as tables

from models.Accessory import Accessory
from models.Material import Material
from models.OperationRef import OperationRef
from models.Product import Product
from models.ProductForSale import ProductForSale
from models.TechnicalProcess import TechnicalProcess


class AccessoryTable(tables.Table):
    actions = tables.TemplateColumn(
        '''
        <a href="{% url "accessory_update" record.component_code %}" class="btn btn-sm btn-primary">Изменить</a>
        <a href="{% url "accessory_delete" record.component_code %}" class="btn btn-sm btn-danger">Удалить</a>
        ''',
        verbose_name='Действия',
        orderable=False
    )

    class Meta:
        model = Accessory
        fields = ('name', 'cost', 'actions')
        template_name = 'django_tables2/bootstrap4.html'
        attrs = {'class': 'table table-bordered table-striped'}


class MaterialTable(tables.Table):
    class Meta:
        model = Material
        template_name = 'django_tables2/bootstrap4.html'
        fields = ('name', 'cost')
        attrs = {'class': 'table table-bordered table-striped'}


class OperationRefTable(tables.Table):
    class Meta:
        model = OperationRef
        template_name = 'django_tables2/bootstrap4.html'
        fields = ('hour_cost', 'hour_count')
        attrs = {'class': 'table table-bordered table-striped'}

class ProductTable(tables.Table):
    product_code = tables.Column(visible=False)   # скрыли ID
    actions = tables.TemplateColumn(
        '''
        <a href="{% url "product_detail" record.product_code %}" class="btn btn-sm btn-info">Состав</a>
        <a href="{% url "product_update" record.product_code %}" class="btn btn-sm btn-primary">Изменить</a>
        <a href="{% url "product_delete" record.product_code %}" class="btn btn-sm btn-danger">Удалить</a>
        ''',
        verbose_name='Действия',
        orderable=False
    )

    class Meta:
        model = Product
        fields = ('name', 'actions')
        template_name = 'django_tables2/bootstrap4.html'
        attrs = {'class': 'table table-bordered table-striped'}


class ProductForSaleTable(tables.Table):
    product_name = tables.Column(accessor='product_code.name', verbose_name='Продукт')

    class Meta:
        model = ProductForSale
        template_name = 'django_tables2/bootstrap4.html'
        fields = ('product_name', 'name', 'cost')
        attrs = {'class': 'table table-bordered table-striped'}


class TechnicalProcessTable(tables.Table):
    accessory_name = tables.Column(accessor='accessory.name', verbose_name='Комплектующее')
    actions = tables.TemplateColumn(
        '''
        <a href="{% url "technicalprocess_detail" record.process_number %}" class="btn btn-sm btn-info">Детали</a>
        <a href="{% url "technicalprocess_update" record.process_number %}" class="btn btn-sm btn-primary">Изменить</a>
        <a href="{% url "technicalprocess_delete" record.process_number %}" class="btn btn-sm btn-danger">Удалить</a>
        ''',
        verbose_name='Действия',
        orderable=False
    )

    class Meta:
        model = TechnicalProcess
        fields = ('accessory_name', 'actions')
        template_name = 'django_tables2/bootstrap4.html'
        attrs = {'class': 'table table-bordered table-striped'}
