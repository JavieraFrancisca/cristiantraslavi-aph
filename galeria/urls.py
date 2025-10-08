from django.urls import path
from . import views

app_name = 'galeria'
urlpatterns = [
    path('portfolio/', views.PortfolioView.as_view(), name='portfolio'),
]
