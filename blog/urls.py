from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='home'),
    path('product/<int:id>/', views.product_detail, name='product_detail'),
    path('blog/', views.post_list, name='post_list'),
    path('blog/post/<int:id>/', views.post_detail, name='post_detail'),
    path('about/', views.about, name='about'),
]
