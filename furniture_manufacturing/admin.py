from django.contrib import admin

from models import (
    Material,
    OperationRef,
    Accessory,
    ProcessMaterial,
    ProcessOperation,
)


@admin.register(Material.Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ('name', 'cost')
    search_fields = ('name',)

@admin.register(OperationRef.OperationRef)
class OperationRefAdmin(admin.ModelAdmin):
    list_display = ('operation_number', 'hour_cost', 'hour_count')

@admin.register(Accessory.Accessory)
class AccessoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'cost')
    search_fields = ('name',)

class ProcessMaterialInline(admin.TabularInline):
    model = ProcessMaterial
    extra = 1

class ProcessOperationInline(admin.TabularInline):
    model = ProcessOperation
    extra = 1
