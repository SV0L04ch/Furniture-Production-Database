from django.contrib import admin
from .models import Material, OperationRef, Accessory

@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ('name', 'cost')
    search_fields = ('name',)

@admin.register(OperationRef)
class OperationRefAdmin(admin.ModelAdmin):
    list_display = ('id', 'hour_cost', 'hour_count')

@admin.register(Accessory)
class AccessoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'cost')
    search_fields = ('name',)