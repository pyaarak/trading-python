from django.db import models

# Create your models here.
class News(models.Model):
    title = models.CharField(max_length=500)
    description = models.TextField(null=True, blank=True)
    source = models.CharField(max_length=255)
    url = models.TextField(null=True, blank=True)
    published_at = models.DateTimeField()
    sentiment = models.FloatField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title