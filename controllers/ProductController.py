from django_tables2 import SingleTableMixin
from django_filters.views import FilterView
from django.views.generic import CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy

from catalog.filters import ProductFilter
from catalog.tables import ProductTable
from models.Product import Product


class ProductListView(SingleTableMixin, FilterView):
    table_class = ProductTable
    model = Product
    template_name = 'product_list.html'
    filterset_class = ProductFilter

class ProductCreateView(CreateView):
    model = Product
    fields = ['name']
    template_name = 'product_form.html'
    success_url = reverse_lazy('product_list')

class ProductUpdateView(UpdateView):
    model = Product
    fields = ['name']
    template_name = 'product_form.html'
    success_url = reverse_lazy('product_list')

class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'product_confirm_delete.html'
    success_url = reverse_lazy('product_list')

class ProductDetailView(DetailView):
    model = Product
    template_name = 'product_detail.html'
    context_object_name = 'product'
