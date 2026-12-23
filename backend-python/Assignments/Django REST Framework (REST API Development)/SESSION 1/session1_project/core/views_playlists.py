"""
Task 1
-------
Create a Django REST Framework API endpoint /api/playlists/ for a music app
that is protected using BasicAuthentication. Only authenticated users should
be able to view the list of playlists.
"""

from rest_framework import generics
from rest_framework.authentication import BasicAuthentication
from rest_framework.permissions import IsAuthenticated

from .models import Playlist
from .serializers import PlaylistSerializer


class PlaylistListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/playlists/  -> list all playlists (requires Basic Auth)
    POST /api/playlists/  -> create a playlist for the logged-in user
    """
    queryset = Playlist.objects.all().order_by("-created_at")
    serializer_class = PlaylistSerializer

    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
