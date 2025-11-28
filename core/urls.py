from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
]
from django.urls import path
from .views import articles_list

urlpatterns = [
    path("api/articles/", articles_list),
]

path("api/sum/", views.calc_sum),