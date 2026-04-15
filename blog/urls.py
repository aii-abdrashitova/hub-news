from django.urls import path 
from .views import home, create_news, detail_news, update_news, delete_news

urlpatterns = [
    path('', home, name='home'),
    path('create/', create_news, name='create_news'),
    path('detail/<int:id>/', detail_news, name='detail_news'), 
    path('update/<int:id>/', update_news, name='update_news'),
    path('delete/<int:id>/', delete_news, name='delete_news'),
]