# core/models.py
from django.db import models
from django.contrib.auth.models import User
import json

class UserProfile(models.Model):
    """Modelo de perfil extendido para guardar configuración por usuario."""
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    burnout_threshold = models.IntegerField(default=15)
    # Almacenado como JSON para el horario semanal (Lunes-Domingo)
    schedule_json = models.TextField(default=json.dumps({
        0: {'name': 'Lunes', 'start': '09:00', 'end': '17:00'},
        1: {'name': 'Martes', 'start': '09:00', 'end': '17:00'},
        2: {'name': 'Miércoles', 'start': '09:00', 'end': '17:00'},
        3: {'name': 'Jueves', 'start': '09:00', 'end': '17:00'},
        4: {'name': 'Viernes', 'start': '09:00', 'end': '17:00'},
        5: {'name': 'Sábado', 'start': '10:00', 'end': '18:00'},
        6: {'name': 'Domingo', 'start': '00:00', 'end': '00:00'}
    }))

    def get_weekly_schedule(self):
        """Devuelve el horario como diccionario de Python."""
        return json.loads(self.schedule_json)
    
    def set_weekly_schedule(self, schedule_data):
        """Guarda el horario desde un diccionario."""
        self.schedule_json = json.dumps(schedule_data)
        self.save()

    @staticmethod
    def get_default_schedule():
        """Devuelve el horario semanal por defecto."""
        return json.loads(UserProfile._meta.get_field('schedule_json').get_default())
    
    def __str__(self):
        return f"Perfil de {self.user.username}"

class Task(models.Model):
    """Modelo para las tareas del planificador."""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.CharField(max_length=255)
    effort = models.IntegerField(default=1)
    day = models.DateField()
    time = models.TimeField(null=True, blank=True)
    duration = models.FloatField(default=0.5)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.user.username}] {self.text}"