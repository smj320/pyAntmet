from django.urls import path
from . import views

app_name='antmet01_app'

urlpatterns = [
    path('', views.index, name='index'),
    path('search', views.search, name='search'),
    path('detail', views.detail, name='detail'),
    path('list', views.list, name='list')
]