import django_filters

from models.Accessory import Accessory
from models.Material import Material
from models.OperationRef import OperationRef
from models.Product import Product
from models.ProductForSale import ProductForSale
from models.TechnicalProcess import TechnicalProcess


class AccessoryFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='icontains', label='Название')
    cost_min = django_filters.NumberFilter(field_name='cost', lookup_expr='gte', label='Цена от')
    cost_max = django_filters.NumberFilter(field_name='cost', lookup_expr='lte', label='Цена до')

    class Meta:
        model = Accessory
        fields = ['name', 'cost']

class MaterialFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='icontains')
    cost_min = django_filters.NumberFilter(field_name='cost', lookup_expr='gte')
    cost_max = django_filters.NumberFilter(field_name='cost', lookup_expr='lte')

    class Meta:
        model = Material
        fields = ['name', 'cost']

class OperationRefFilter(django_filters.FilterSet):
    hour_cost_min = django_filters.NumberFilter(field_name='hour_cost', lookup_expr='gte')
    hour_cost_max = django_filters.NumberFilter(field_name='hour_cost', lookup_expr='lte')
    hour_count_min = django_filters.NumberFilter(field_name='hour_count', lookup_expr='gte')
    hour_count_max = django_filters.NumberFilter(field_name='hour_count', lookup_expr='lte')

    class Meta:
        model = OperationRef
        fields = ['hour_cost', 'hour_count']

class ProductFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='icontains')

    class Meta:
        model = Product
        fields = ['name']

class ProductForSaleFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='icontains')
    cost_min = django_filters.NumberFilter(field_name='cost', lookup_expr='gte')
    cost_max = django_filters.NumberFilter(field_name='cost', lookup_expr='lte')

    class Meta:
        model = ProductForSale
        fields = ['name', 'cost']

class TechnicalProcessFilter(django_filters.FilterSet):
    accessory_name = django_filters.CharFilter(
        field_name='accessory__name',
        lookup_expr='icontains',
        label='Название комплектующего'
    )

    class Meta:
        model = TechnicalProcess
        fields = ['accessory_name']
