from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import BotUser


@api_view(['GET'])
def check_user(request, username):
    """
    Scenario 1: User exists or not
    """
    exists = BotUser.objects.filter(username=username).exists()

    return Response({
        "username": username,
        "exists": exists
    })


@api_view(['GET'])
def check_activation(request, username):
    """
    Scenario 2: User activated or not
    """
    try:
        user = BotUser.objects.get(username=username)
        return Response({
            "username": username,
            "is_active": user.is_active
        })
    except BotUser.DoesNotExist:
        return Response({
            "error": "User not found"
        }, status=404)


@api_view(['GET'])
def check_doc_access(request, username):
    """
    Scenario 3: Doc permission
    """
    try:
        user = BotUser.objects.get(username=username)
        return Response({
            "username": username,
            "doc_access": user.has_doc_access
        })
    except BotUser.DoesNotExist:
        return Response({
            "error": "User not found"
        }, status=404)
