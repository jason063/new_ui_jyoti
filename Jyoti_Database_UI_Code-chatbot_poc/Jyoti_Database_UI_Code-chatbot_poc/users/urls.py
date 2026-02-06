from django.urls import path
from . import views

urlpatterns = [
    path('check-user/<str:username>/', views.check_user),
    path('check-activation/<str:username>/', views.check_activation),
    path('check-doc-access/<str:username>/', views.check_doc_access),
]
