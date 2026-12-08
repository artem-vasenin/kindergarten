from django.views.generic import TemplateView


class DetailsView(TemplateView):
    """ Контроллер главной страницы """
    template_name = 'home/details.html'
    extra_context = {'title': 'Главная страница', 'test': 'Привет Site'}
