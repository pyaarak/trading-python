from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Leaderboard

class LeaderboardAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        leaderboard = Leaderboard.objects.order_by("-total_value")
        data = [
            {'id':lb.id, "username": lb.user.username, "total_value": lb.total_value, "rank": lb.rank}
            for lb in leaderboard
        ]
        return Response(data)