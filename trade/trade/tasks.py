# trading/tasks.py

from celery import shared_task
from decimal import Decimal
from trading.models import Portfolio, Holding
from leaderboard.models import Leaderboard

@shared_task
def update_leaderboard_task():

    users_data = []

    portfolios = Portfolio.objects.select_related("user").all()

    for portfolio in portfolios:
        total_value = Decimal(portfolio.cash_balance)

        holdings = Holding.objects.filter(portfolio=portfolio).select_related("asset")

        for h in holdings:
            current_price = h.asset.price
            total_value += current_price * h.quantity

        users_data.append({
            "user": portfolio.user,
            "value": total_value
        })

    # Sort users by value
    users_data.sort(key=lambda x: x["value"], reverse=True)

    # Update leaderboard
    for rank, data in enumerate(users_data, start=1):
        Leaderboard.objects.update_or_create(
            user=data["user"],
            defaults={
                "total_value": data["value"],
                "rank": rank
            }
        )