from django.db import models
from users.models import User

# Create your models here.
class Leaderboard(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="leaderboard"
    )
    rank = models.PositiveIntegerField(default=0)
    total_value = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0
    )
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.rank} - {self.user.username} (${self.total_value})"