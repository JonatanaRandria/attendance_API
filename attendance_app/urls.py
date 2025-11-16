# attendance_app/urls.py

from django.urls import path
from .views import ping_view
# N'importez PAS les autres vues (EventViewSet, PresenceCheckInView) pour le moment.

# Définition de la liste des patterns d'URLs
urlpatterns = [
    # L'endpoint de test simple, accessible via /api/ping/
    path('ping/', ping_view, name='api_ping'),
]

# Le 'router' et les autres chemins seront ajoutés après validation.