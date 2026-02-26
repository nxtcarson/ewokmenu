from django.urls import path
from django.contrib.auth.views import LoginView
from . import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('login/', LoginView.as_view(template_name='cafeteria/login.html'), name='login'),
    path('secret-menu/', views.secret_menu, name='secret_menu'),
    path('logout/', views.logout_view, name='logout'),
]
