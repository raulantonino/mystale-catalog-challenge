from django.urls import path

from .views import (
    CreatureCreateView,
    CreatureDeleteView,
    CreatureDetailView,
    CreatureListView,
    CreatureUpdateView,
)

app_name = 'creatures'

urlpatterns = [
    path('', CreatureListView.as_view(), name='list'),
    path('crear/', CreatureCreateView.as_view(), name='create'),
    path('<int:pk>/', CreatureDetailView.as_view(), name='detail'),
    path('<int:pk>/editar/', CreatureUpdateView.as_view(), name='update'),
    path('<int:pk>/eliminar/', CreatureDeleteView.as_view(), name='delete'),
]