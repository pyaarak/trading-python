import requests
from celery import shared_task
from .models import News
from datetime import datetime

@shared_task
def fetch_news_task():
    url = "https://newsapi.org/v2/top-headlines?category=business&apiKey=f7e336fbdf944df8ac21783e0f824f74"
    response = requests.get(url)
    if response.status_code == 200:
        for item in response.json().get("articles", []):
            News.objects.update_or_create(
                title=item["title"],
                defaults={
                    "description": item["description"],
                    "url": item["url"],
                    "source": item["source"]["name"],
                    "published_at": datetime.strptime(item["publishedAt"], "%Y-%m-%dT%H:%M:%SZ"),
                },
            )