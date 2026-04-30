from django.contrib import admin
from django.urls import path

from controllers import (
    ProductForSaleController,
    AccessoriesController,
    OperationRefController,
    ProductController,
    TechnicalProcessController,
    MaterialsController,
    HomeController
)

urlpatterns = [
    # Accessory
    path('accessories/', AccessoriesController.AccessoryListView.as_view(), name='accessory_list'),
    path('accessories/create/', AccessoriesController.AccessoryCreateView.as_view(), name='accessory_create'),
    path('accessories/<int:pk>/update/', AccessoriesController.AccessoryUpdateView.as_view(), name='accessory_update'),
    path('accessories/<int:pk>/delete/', AccessoriesController.AccessoryDeleteView.as_view(), name='accessory_delete'),

    # Material
    path('materials/', MaterialsController.MaterialListView.as_view(), name='material_list'),
    path('materials/create/', MaterialsController.MaterialCreateView.as_view(), name='material_create'),
    path('materials/<int:pk>/update/', MaterialsController.MaterialUpdateView.as_view(), name='material_update'),
    path('materials/<int:pk>/delete/', MaterialsController.MaterialDeleteView.as_view(), name='material_delete'),

    # OperationRef
    path('operations/', OperationRefController.OperationRefListView.as_view(), name='operationref_list'),
    path('operations/create/', OperationRefController.OperationRefCreateView.as_view(), name='operationref_create'),
    path('operations/<int:pk>/update/', OperationRefController.OperationRefUpdateView.as_view(), name='operationref_update'),
    path('operations/<int:pk>/delete/', OperationRefController.OperationRefDeleteView.as_view(), name='operationref_delete'),

    # Product
    path('products/', ProductController.ProductListView.as_view(), name='product_list'),
    path('products/create/', ProductController.ProductCreateView.as_view(), name='product_create'),
    path('products/<int:pk>/update/', ProductController.ProductUpdateView.as_view(), name='product_update'),
    path('products/<int:pk>/delete/', ProductController.ProductDeleteView.as_view(), name='product_delete'),
    path('products/<int:pk>/', ProductController.ProductDetailView.as_view(), name='product_detail'),

    # ProductForSale
    path('productsforsale/', ProductForSaleController.ProductForSaleListView.as_view(), name='productforsale_list'),
    path('productsforsale/create/', ProductForSaleController.ProductForSaleCreateView.as_view(), name='productforsale_create'),
    path('productsforsale/<int:pk>/update/', ProductForSaleController.ProductForSaleUpdateView.as_view(), name='productforsale_update'),
    path('productsforsale/<int:pk>/delete/', ProductForSaleController.ProductForSaleDeleteView.as_view(), name='productforsale_delete'),

    # Техпроцессы
    path('techprocesses/', TechnicalProcessController.TechnicalProcessListView.as_view(), name='technicalprocess_list'),
    path('techprocesses/<int:pk>/', TechnicalProcessController.TechnicalProcessDetailView.as_view(), name='technicalprocess_detail'),
    path('techprocesses/create/', TechnicalProcessController.TechnicalProcessCreateView.as_view(), name='technicalprocess_create'),
    path('techprocesses/<int:pk>/update/', TechnicalProcessController.TechnicalProcessUpdateView.as_view(), name='technicalprocess_update'),
    path('techprocesses/<int:pk>/delete/', TechnicalProcessController.TechnicalProcessDeleteView.as_view(), name='technicalprocess_delete'),

    # Admin
    path('admin/', admin.site.urls),
    path('', HomeController.HomeController.as_view(), name='home'),
]
