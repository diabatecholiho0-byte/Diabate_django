from django.shortcuts import render
from . models import *
from django.views.generic import ListView

# # Create your views here.
# def home(request):
#   donnees = Produits.objects.all()
#   context = {'donnees':donnees}
#   return render(request, 'home.html', context)

class Affichage(ListView):
  template_name = 'home.html'
  queryset = Produits.objects.all()