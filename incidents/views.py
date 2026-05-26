from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, HttpResponseForbidden
from django.contrib.auth.decorators import login_required
from .models import Incident
from accounts.models import UserProfile
from .forms import IncidentForm

@login_required
def home(request):
    incidents = Incident.objects.all()
    return render(request, 'incidents/home.html', {'incidents': incidents})

@login_required
def create(request):
    form = IncidentForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        incident = form.save(commit=False) 
        incident.reported_by = request.user 
        incident.save() 
        return redirect('incidents:home')
    return render(request, 'incidents/create.html', {'form': form})

@login_required
def detail(request, pk):
    incident = get_object_or_404(Incident, pk=pk)
    return render(request, 'incidents/detail.html', {'incident': incident})

@login_required
def update(request, pk):
    profile = UserProfile.objects.get(user=request.user)
    if not profile.is_admin():
        return HttpResponseForbidden('Only admins can edit incidents.')
    
    incident = get_object_or_404(Incident, pk=pk)
    if request.method == 'POST':
        incident.title = request.POST.get('title', incident.title)
        incident.description = request.POST.get('description', incident.description)
        incident.save()
        return redirect('incidents:detail', pk=incident.pk)
    
    return render(request, 'incidents/update.html', {'incident': incident})

@login_required
def delete(request, pk):
    profile = UserProfile.objects.get(user=request.user)
    if not profile.is_admin():
        return HttpResponseForbidden('Only admins can delete incidents.')
        
    incident = get_object_or_404(Incident, pk=pk)
    if request.method == 'POST':
        incident.delete()
        return redirect('incidents:home')
    
    return render(request, 'incidents/confirm_delete.html', {'incident': incident})