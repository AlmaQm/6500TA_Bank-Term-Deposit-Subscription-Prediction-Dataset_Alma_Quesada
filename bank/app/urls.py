from django.urls import path, include
from django.contrib.auth import views as auth_views
from rest_framework.routers import DefaultRouter
from django.contrib.auth.views import LoginView
from .views import (
    ClienteListView, ClienteDetailView,
    ClienteCreateView, ClienteUpdateView, ClienteDeleteView,
    RegistroView, contacto_view
)

app_name = 'app'

urlpatterns = [

    #LogIn
        path('login/', LoginView.as_view(), name='login'),

    #Registro usando la vista de Django
        path('registro/', RegistroView.as_view(), name='registro'),
    
    #Formmulario
        path('form/', contacto_view, name='form'),

    #muestra la lista de clientes cuando entras a /app/
    path('', ClienteListView.as_view(), name='cliente_list'),

    #path('<int:pk/editar/' - muestra el detalle de un cliente por su ID o PK
    path('<int:pk>/', ClienteDetailView.as_view(), name='detalle_cliente'),

    #form para crear un nuevo cliente
    path('crear/', ClienteCreateView.as_view(), name ='crear_cliente'),

    #
    path('editar/<int:pk>/', ClienteUpdateView.as_view(), name='editar_cliente'),

    #elimina el cliente y luego redirige a cliente_list
    path('borrar/<int:pk>/', ClienteDeleteView.as_view(), name='borrar_cliente'),

    ]