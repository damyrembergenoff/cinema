from rest_framework import viewsets, generics
from rest_framework.permissions import AllowAny 
from .models import Movie, Hall, Session
from .serializers import MovieSerializer, HallSerializer, SessionSerializer
from django.utils.timezone import now
from users.permissions import IsAdmin

# Create your views here.
class MovieAdminViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [IsAdmin]

class MovieUserListView(generics.ListAPIView):
    serializer_class = MovieSerializer
    queryset = Movie.objects.all()
    permission_classes = [AllowAny]

class MovieUserDetailView(generics.RetrieveAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    Permission_classes = [AllowAny]

class HallAdminViewSet(viewsets.ModelViewSet):
    queryset = Hall.objects.all()
    serializer_class = HallSerializer
    permission_classes = [IsAdmin]

class SessionAdminViewSet(viewsets.ModelViewSet):
    queryset = Session.objects.all()
    serializer_class = SessionSerializer
    permission_classes = [IsAdmin]

class SessionUserListView(generics.ListAPIView):
    serializer_class = SessionSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Session.objects.filter(start_time__gte=now())

class SessionUserDetailView(generics.RetrieveAPIView):
    queryset = Session.objects.all()
    serializer_class = SessionSerializer
    permission_classes = [AllowAny]