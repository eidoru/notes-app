from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('create/', views.create_note, name='create'),

    path('<int:note_id>/', views.view_note, name='view'),
    path('<int:note_id>/edit/', views.edit_note, name='edit'),
    path('<int:note_id>/delete/', views.delete_note, name='delete'),
]
