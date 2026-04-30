from django.views.generic import TemplateView


class HomeController(TemplateView):
    template_name = 'home.html'
