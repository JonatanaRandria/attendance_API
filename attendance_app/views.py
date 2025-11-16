# attendance_app/views.py

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
# (Vous pouvez laisser les autres imports des modèles et ViewSets pour plus tard ou les commenter/supprimer pour le moment)

@api_view(['GET'])
def ping_view(request):
    """
    Simple endpoint to check the API status.
    Returns 200 OK and a simple message.
    """
    return Response(
        {'status': 'success', 'message': 'Attendance API is operational!'},
        status=status.HTTP_200_OK
    )

# ... (Laissez vos autres vues et ViewSets en place, même si non utilisés pour le ping)