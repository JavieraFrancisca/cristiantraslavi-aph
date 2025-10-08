from django.views.generic import TemplateView

class HomeView(TemplateView):
    template_name = 'core/pages/home.html'

class AboutView(TemplateView):
    template_name = 'core/pages/about.html'

class ContactView(TemplateView):
    template_name = 'core/pages/contact.html'
