from rest_framework.views import APIView
from rest_framework.response import Response
from .models import News
from rest_framework.permissions import IsAuthenticated

class NewsAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        news = News.objects.order_by("-published_at")[:50]
        data = [
            {"title": n.title, "description": n.description, "url": n.url, "source": n.source, "published_at": n.published_at}
            for n in news
        ]
        return Response(data)