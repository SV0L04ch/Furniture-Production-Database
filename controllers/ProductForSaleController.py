from django_tables2 import SingleTableMixin
from django_filters.views import FilterView
from django.views.generic import CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy

from catalog.filters import ProductForSaleFilter
from catalog.tables import ProductForSaleTable
from models.ProductForSale import ProductForSale


class ProductForSaleListView(SingleTableMixin, FilterView):
    table_class = ProductForSaleTable
    model = ProductForSale
    template_name = 'productforsale_list.html'
    filterset_class = ProductForSaleFilter

class ProductForSaleCreateView(CreateView):
    model = ProductForSale
    fields = ['product_code', 'name', 'cost']
    template_name = 'productforsale_form.html'
    success_url = reverse_lazy('productforsale_list')

class ProductForSaleUpdateView(UpdateView):
    model = ProductForSale
    fields = ['product_code', 'name', 'cost']
    template_name = 'productforsale_form.html'
    success_url = reverse_lazy('productforsale_list')

class ProductForSaleDeleteView(DeleteView):
    model = ProductForSale
    template_name = 'productforsale_confirm_delete.html'
    success_url = reverse_lazy('productforsale_list')

class ProductDetailView(DetailView):
    """Детальная страница продукта"""
    model = ProductForSale
    template_name = 'product_detail.html'
    context_object_name = 'product'
