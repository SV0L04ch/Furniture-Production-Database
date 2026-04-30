from django_tables2 import SingleTableMixin
from django_filters.views import FilterView
from django.views.generic import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

from catalog.filters import OperationRefFilter
from catalog.tables import OperationRefTable
from models.OperationRef import OperationRef


class OperationRefListView(SingleTableMixin, FilterView):
    table_class = OperationRefTable
    model = OperationRef
    template_name = 'operationref_list.html'
    filterset_class = OperationRefFilter

class OperationRefCreateView(CreateView):
    model = OperationRef
    fields = ['hour_cost', 'hour_count']
    template_name = 'operationref_form.html'
    success_url = reverse_lazy('operationref_list')

class OperationRefUpdateView(UpdateView):
    model = OperationRef
    fields = ['hour_cost', 'hour_count']
    template_name = 'operationref_form.html'
    success_url = reverse_lazy('operationref_list')

class OperationRefDeleteView(DeleteView):
    model = OperationRef
    template_name = 'operationref_confirm_delete.html'
    success_url = reverse_lazy('operationref_list')
