from django.views.generic import TemplateView
from django.core.paginator import Paginator
from .models import Project

class PortfolioView(TemplateView):
    template_name = 'galeria/portfolio.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        projects_list = Project.objects.all()
        paginator = Paginator(projects_list, 9)
        page_number = self.request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        
        context['page_obj'] = page_obj
        return context
