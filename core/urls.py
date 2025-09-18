"""from django.urls import path
from . import views

urlpatterns = [
    # Client endpoints
    path('clients/', views.ClientListCreateAPIView.as_view(), name='client-list-create'),
    path('clients/<int:pk>/', views.ClientRetrieveUpdateDestroyAPIView.as_view(), name='client-detail'),

    # Project endpoints for a client
    path('clients/<int:client_id>/projects/', views.ProjectCreateAPIView.as_view(), name='project-create'),

    # List all projects assigned to logged-in user
    path('projects/', views.UserProjectsListAPIView.as_view(), name='user-projects'),
]
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ClientViewSet, ProjectViewSet

router = DefaultRouter()
router.register(r'clients', ClientViewSet, basename='client')
router.register(r'projects', ProjectViewSet, basename='project')

urlpatterns = [
    path('', include(router.urls)),
]
