from django.urls import path
from . import views

app_name = 'fdapp'

urlpatterns = [
    path('', views.home_view, name='home'),
    path ('post/<int:pk>/', views.post_detail_view, name='post_detail'),
    # path( 'about/', views.about_view, name='about'),
    # path( 'contact/', views.contact_view, name='contact'),
   
]