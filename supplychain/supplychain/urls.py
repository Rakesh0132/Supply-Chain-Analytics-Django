from django.contrib import admin
from django.urls import path, include
from dashboard import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.analytics_dashboard),
    path('dashboard/', views.analytics_dashboard, name='dashboard'),
    path('insights/', views.insights_page, name='insights'),
    path('', views.analytics_dashboard, name='analytics_dashboard'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('', views.analytics_dashboard, name='dashboard'),
    path('orders/', views.orders_page, name='orders'),
    path('performance/', views.performance_page, name='performance'),
]