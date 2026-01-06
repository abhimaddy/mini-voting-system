from django.shortcuts import render
from django.http import HttpResponse
from .models import Candidate

# Create your views here.
def home(request):
    candidates_data = Candidate.objects.all()
    context = {
        'candidates' : candidates_data,
        'title': 'mini voting system'
    }
    
    return render(request, 'voting/home.html',context)
