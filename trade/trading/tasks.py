from celery import shared_task
from decimal import Decimal
from .models import Asset

@shared_task
def increase_asset_price():
    assets = Asset.objects.all()

    for asset in assets:
        asset.price = asset.price + Decimal("0.3")
        asset.save()

    return f"{assets.count()} assets updated"