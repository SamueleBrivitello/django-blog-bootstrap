from . import views
from django.urls import path

# Preparazione URL del nostro progetto  

urlpatterns= [
    path('',views.PostList.as_view(),name='home'),
    path('<slug:slug>/',views.PostDetail.as_view(),name='post_detail')]
