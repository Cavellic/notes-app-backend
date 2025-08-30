from django.urls import path
from . import views

urlpatterns = [
    path('', views.getRoutes, name='get_routes'),
    path('notes/', views.getNotes, name = 'get_notes'),
    path('notes/create', views.createNote, name = 'create_notes'),
    path('notes/<str:pk>', views.getNote, name = 'get_note'),
    path('notes/<str:pk>/update', views.updateNote, name = 'update_note'),
    path('notes/<str:pk>/delete', views.deleteNote, name = 'delete_note')
]
