from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from trading.models import Portfolio, Holding, Trade, Asset
from django.shortcuts import get_object_or_404
from decimal import Decimal, InvalidOperation
from django.db import transaction
from .serializers import StockSerializer
from rest_framework import status

class PortfolioAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        portfolio, _ = Portfolio.objects.get_or_create(user=request.user)
        holdings = Holding.objects.filter(portfolio=portfolio)

        return Response({
            "cash_balance": portfolio.cash_balance,
            "holdings": [
                {
                    "id": h.asset.id,
                    "asset_symbol": h.asset.symbol,  # serialize the asset
                    "asset_name": h.asset.name,
                    "quantity": h.quantity,
                    "average_price": float(h.average_price)
                }
                for h in holdings
            ]
        })
    
class HoldingsAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        portfolio = Portfolio.objects.get(user=request.user)
        holdings = Holding.objects.filter(portfolio=portfolio)
        data = [{"asset": h.asset, "quantity": h.quantity} for h in holdings]
        return Response(data)

class AddCashAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):

        try:
            amount = Decimal(request.data.get("amount"))

            if amount <= 0:
                return Response({"error": "Invalid amount"}, status=400)

        except InvalidOperation:
            return Response({"error": "Amount must be a number"}, status=400)

        portfolio = Portfolio.objects.get(user=request.user)
        portfolio.cash_balance += amount
        portfolio.save()

        return Response({
            "message": "Cash added",
            "cash_balance": portfolio.cash_balance
        })

class StockListAPIView(APIView):

    def get(self, request):

        stocks = Asset.objects.all()

        data = [
            {
                "id": stock.id,
                "symbol": stock.symbol,
                "name": stock.name,
                "price": stock.price
            }
            for stock in stocks
        ]

        return Response(data)
    
class AllStocksAPIView(APIView):
    permission_classes = [IsAuthenticated]  # or IsAdminUser if only admins

    def get(self, request):
        stocks = Asset.objects.all().order_by("symbol")  # optional ordering
        serializer = StockSerializer(stocks, many=True)
        return Response(serializer.data)

class AddStockAPIView(APIView):
    # permission_classes = [IsAdminUser]  # only admins can add assets

    def post(self, request):
        serializer = StockSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)     

class BuySellAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            user = request.user
            portfolio = get_object_or_404(Portfolio, user=user)

            action = request.data.get("action")
            asset_symbol = request.data.get("asset")
            quantity = request.data.get("quantity")

            # Validate action
            if action not in ["BUY", "SELL"]:
                return Response({"error": "Invalid action"}, status=400)
            
            stock = get_object_or_404(Asset, symbol=asset_symbol)

            # Validate quantity and price
            try:
                quantity = int(quantity)
                price = Decimal(stock.price)
                if quantity <= 0 or price <= 0:
                    raise ValueError
            except (TypeError, ValueError, InvalidOperation):
                return Response({"error": "Invalid quantity or price"}, status=400)

            # Get the Stock object

            with transaction.atomic():
                holdings, _ = Holding.objects.get_or_create(
                    portfolio=portfolio, asset=stock, defaults={"quantity": 0, "average_price": 0.00}
                )

                if action == "BUY":
                    total_cost = stock.price * quantity
                    if portfolio.cash_balance < total_cost:
                        return Response({"error": "Insufficient balance"}, status=400)

                    # Calculate new average price
                    if holdings.quantity == 0:
                        holdings.average_price = stock.price
                    else:
                        holdings.average_price = (
                            (holdings.average_price * holdings.quantity + stock.price * quantity)
                            / (holdings.quantity + quantity)
                        )
                    # Update holdings and portfolio
                    holdings.quantity += quantity
                    portfolio.cash_balance -= total_cost

                elif action == "SELL":
                    if holdings.quantity < quantity:
                        return Response({"error": "Insufficient holdings"}, status=400)
                    total_gain = stock.price * quantity
                    portfolio.cash_balance += total_gain
                    holdings.quantity -= quantity


                holdings.save()
                portfolio.save()

                # Record the trade
                Trade.objects.create(
                    user=user,
                    portfolio=portfolio,
                    asset=stock,
                    quantity=quantity,
                    price=Decimal(stock.price),
                    trade_type=action
                )

            return Response({"success": True})
        except Exception as e:
            print(e, 'asdsadsad')
            return Response({"error": "Internal Server Error"}, status=400)
