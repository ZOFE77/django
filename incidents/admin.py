from django.contrib import admin
from .models import Incident

@admin.register(Incident)
class IncidentAdmin(admin.ModelAdmin): # <-- CORREGIDO: Sin el signo '='
    list_display = ('title', 'reported_at')
    search_fields = ('title', 'description')
    list_filter = ('reported_at',)

# Register your models here.