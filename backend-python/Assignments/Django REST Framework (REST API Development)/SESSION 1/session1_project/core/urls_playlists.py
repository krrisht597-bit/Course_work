from django.urls import path

from .views_playlists import PlaylistListCreateView

urlpatterns = [
    path("", PlaylistListCreateView.as_view(), name="playlist-list-create"),
]
