from django.urls import path

from . import views

urlpatterns = [
    path('', views.note_list, name='list'),
    path('create/', views.note_create, name='create'),

    path('<int:note_id>/', views.note_view, name='view'),
    path('<int:note_id>/edit/', views.note_edit, name='edit'),
    path('<int:note_id>/delete/', views.note_delete, name='delete'),

    # Fun page (Cat Facts + Animechan)
    path('fun/', views.fun_page, name='fun'),
    path('api/cat-fact/', views.api_cat_fact, name='api_cat_fact'),
    path('api/anime-quote/', views.api_anime_quote, name='api_anime_quote'),
]
