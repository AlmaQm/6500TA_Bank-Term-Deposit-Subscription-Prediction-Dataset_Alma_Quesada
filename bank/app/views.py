from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Client
from .forms import ContactoForm

from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from django.contrib.auth.forms import UserCreationForm

CLIENT_FIELDS = ['name', 'age', 'contact', 'job', 'balance', 'marital', 'default', 'housing',
'loan', 'education']

class RegistroView(CreateView):
    form_class = UserCreationForm
    template_name = 'registration/registro.html'  # tu plantilla de registro
    success_url = reverse_lazy('login')

class ClienteListView(ListView): #model: le dice a django que tabla debe consultar
    model = Client
    template_name = 'cliente_list.html'
    context_object_name = 'clientes'

class ClienteDetailView(DetailView):
    model = Client
    template_name = 'cliente_detail.html'
    context_object_name = 'object'

class ClienteCreateView(CreateView):
    model = Client
    template_name = 'cliente_form.html'
    fields = ['age', 'balance', 'contact', 'default', 'housing', 'loan', 'job', 'marital', 'education', 'poutcome']
    success_url = reverse_lazy('bank:cliente_list')

class ClienteUpdateView(UpdateView):
    model = Client
    template_name = 'cliente_form.html'
    fields = ['contact', 'job', 'balance', 'marital', 'loan']
    success_url = reverse_lazy('bank:cliente_list')

class ClienteDeleteView(DeleteView):
    model = Client
    template_name = 'cliente_confirm_delete.html'
    success_url = reverse_lazy('bank:cliente_list')

#Formulario
def contacto_view(request):
    form = ContactoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        nombre = form.cleaned_data['nombre']
        email = form.cleaned_data['email']
        telefono = form.cleaned_data['telefono']
    return render(request, 'formulario.html', {
        'form': form,
        'titulo': 'Formulario',
    })