from django_tables2 import SingleTableMixin
from django_filters.views import FilterView
from django.views.generic import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

from catalog.filters import MaterialFilter
from catalog.tables import MaterialTable
from models.Material import Material


class MaterialListView(SingleTableMixin, FilterView):
    table_class = MaterialTable
    model = Material
    template_name = 'material_list.html'
    filterset_class = MaterialFilter

class MaterialCreateView(CreateView):
    model = Material
    fields = ['name', 'cost']
    template_name = 'material_form.html'
    success_url = reverse_lazy('material_list')

class MaterialUpdateView(UpdateView):
    model = Material
    fields = ['name', 'cost']
    template_name = 'material_form.html'
    success_url = reverse_lazy('material_list')

class MaterialDeleteView(DeleteView):
    model = Material
    template_name = 'material_confirm_delete.html'
    success_url = reverse_lazy('material_list')
