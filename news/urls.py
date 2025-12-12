from django.urls import path
from . import views

urlpatterns = [
    path('', views.kategoriyalar_list, name='kategoriyalar_list'),

    path('<slug:kategoriya_slug>/', views.yangiliklar_list, name='yangiliklar_list'),

    path('<slug:kategoriya_slug>/<slug:yangilik_slug>/', views.yangilik_detail, name='yangilik_detail'),
]