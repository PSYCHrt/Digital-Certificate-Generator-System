from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('add/', views.add_certificate, name='add'),

    path('list/', views.certificate_list, name='list'),

    path('edit/<int:id>/', views.edit_certificate, name='edit'),

    path('delete/<int:id>/', views.delete_certificate, name='delete'),

    path(
        'certificate/<int:id>/',
        views.certificate_view,
        name='certificate'
    ),

]