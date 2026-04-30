from django_tables2 import SingleTableMixin
from django_filters.views import FilterView
from django.views.generic import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

from catalog.filters import AccessoryFilter
from catalog.tables import AccessoryTable
from models.Accessory import Accessory


class AccessoryListView(SingleTableMixin, FilterView):
    table_class = AccessoryTable
    model = Accessory
    template_name = 'accessory_list.html'
    filterset_class = AccessoryFilter

class AccessoryCreateView(CreateView):
    model = Accessory
    fields = ['name', 'cost']
    template_name = 'accessory_form.html'
    success_url = reverse_lazy('accessory_list')

class AccessoryUpdateView(UpdateView):
    model = Accessory
    fields = ['name', 'cost']
    template_name = 'accessory_form.html'
    success_url = reverse_lazy('accessory_list')

class AccessoryDeleteView(DeleteView):
    model = Accessory
    template_name = 'accessory_confirm_delete.html'
    success_url = reverse_lazy('accessory_list')
