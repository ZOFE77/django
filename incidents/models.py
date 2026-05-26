from django.db import models
from django.contrib.auth.models import User # <- Importante añadir esto

class Incident(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    reported_at = models.DateTimeField(auto_now_add=True)
    
    # Nuevos campos requeridos por la Práctica
    updated_at = models.DateTimeField(auto_now=True)
    resolved = models.BooleanField(default=False)
    reported_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='incidents'
    )

    class Meta:
        ordering = ['-reported_at'] # <- Ahora está alineado correctamente

    def __str__(self):
        return self.title