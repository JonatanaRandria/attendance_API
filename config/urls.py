from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # API Main Route
    path('api/', include([
        # Vos endpoints de l'application de présence (events, checkin)
        path('', include('attendance_app.urls')), 
        
        # Vos endpoints d'authentification (si ils sont gérés dans api/auth)
        # Remplacez ceci par le chemin réel de vos urls d'authentification si elles sont personnalisées
        # path('auth/', include('attendance_app.api.auth.urls')), 
        
        # Si vous utilisez l'authentification DRF standard :
    ])),
]