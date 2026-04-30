from django_tables2 import SingleTableMixin
from django_filters.views import FilterView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

from catalog.tables import TechnicalProcessTable
from catalog.filters import TechnicalProcessFilter

from models.TechnicalProcess import TechnicalProcess
from models.ProcessMaterial import ProcessMaterial
from models.ProcessOperation import ProcessOperation


class TechnicalProcessListView(SingleTableMixin, FilterView):
    model = TechnicalProcess
    table_class = TechnicalProcessTable
    template_name = 'technicalprocess_list.html'
    filterset_class = TechnicalProcessFilter

class TechnicalProcessDetailView(DetailView):
    model = TechnicalProcess
    template_name = 'technicalprocess_detail.html'
    context_object_name = 'tech_process'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['materials'] = ProcessMaterial.objects.filter(process=self.object)
        context['operations'] = ProcessOperation.objects.filter(process=self.object)
        return context
class TechnicalProcessCreateView(CreateView):
    model = TechnicalProcess
    fields = ['accessory']   # поле accessory - это внешний ключ на Accessory
    template_name = 'technicalprocess_form.html'
    success_url = reverse_lazy('technicalprocess_list')

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # Ограничиваем выбор только теми комплектующими, у которых ещё нет техпроцесса
        from models.Accessory import Accessory
        used_accessories = TechnicalProcess.objects.values_list('accessory_id', flat=True)
        form.fields['accessory'].queryset = Accessory.objects.exclude(component_code__in=used_accessories)
        return form


class TechnicalProcessUpdateView(UpdateView):
    model = TechnicalProcess
    fields = ['accessory']
    template_name = 'technicalprocess_form.html'
    success_url = reverse_lazy('technicalprocess_list')

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        from models.Accessory import Accessory
        # При редактировании разрешаем выбрать любое комплектующее, кроме тех, у которых уже есть техпроцесс (исключая текущий)
        used_accessories = TechnicalProcess.objects.exclude(pk=self.object.pk).values_list('accessory_id', flat=True)
        form.fields['accessory'].queryset = Accessory.objects.exclude(component_code__in=used_accessories)
        return form


class TechnicalProcessDeleteView(DeleteView):
    model = TechnicalProcess
    template_name = 'technicalprocess_confirm_delete.html'
    success_url = reverse_lazy('technicalprocess_list')
