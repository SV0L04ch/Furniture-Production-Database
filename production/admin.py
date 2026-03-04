from django.contrib import admin
from .models import (
    TechnicalProcess, ProcessMaterial, ProcessOperation,
    Product, ProductComponent, ProductForSale
)

class ProcessMaterialInline(admin.TabularInline):
    model = ProcessMaterial
    extra = 1

class ProcessOperationInline(admin.TabularInline):
    model = ProcessOperation
    extra = 1

@admin.register(TechnicalProcess)
class TechnicalProcessAdmin(admin.ModelAdmin):
    list_display = ('id', 'accessory')
    inlines = [ProcessMaterialInline, ProcessOperationInline]

class ProductComponentInline(admin.TabularInline):
    model = ProductComponent
    extra = 1

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name',)
    inlines = [ProductComponentInline]

@admin.register(ProductForSale)
class ProductForSaleAdmin(admin.ModelAdmin):
    list_display = ('name', 'cost', 'product')