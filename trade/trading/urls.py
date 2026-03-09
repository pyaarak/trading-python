from django.urls import path
from .views import BuySellAPIView, PortfolioAPIView, HoldingsAPIView, AddCashAPIView, AddStockAPIView, AllStocksAPIView

urlpatterns = [
    path("trade/", BuySellAPIView.as_view(), name="trade"),           
    path("portfolio/", PortfolioAPIView.as_view(), name="portfolio"), 
    path("holdings/", HoldingsAPIView.as_view(), name="holdings"),  
    path("add-cash/", AddCashAPIView.as_view(), name="add-cash"), 
    path("add-stock/", AddStockAPIView.as_view(), name="add-stock"), 
    path("get-stock/", AllStocksAPIView.as_view(), name="get-stock"),    
]