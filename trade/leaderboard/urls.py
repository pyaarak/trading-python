from django.urls import path
from .views import LeaderboardAPIView

urlpatterns = [
    path("", LeaderboardAPIView.as_view(), name="leaderboard")
]