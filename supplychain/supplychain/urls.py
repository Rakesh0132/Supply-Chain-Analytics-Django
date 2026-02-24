from django.contrib import admin
from django.urls import path
from dashboard import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.analytics_dashboard),
    path('dashboard/', views.analytics_dashboard, name='dashboard'),
    path('insights/', views.insights_page, name='insights'),
    path('', views.analytics_dashboard, name='analytics_dashboard'),
]