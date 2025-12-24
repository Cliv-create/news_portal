from django.contrib import admin
from django.urls import path
from portal_app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Home page with categories
    path('', views.home, name='home'),
    
    path('category/<int:category_id>/', views.category_detail, name='category_detail'),
    
    path('news/<int:news_id>/', views.news_detail, name='news_detail'),
]