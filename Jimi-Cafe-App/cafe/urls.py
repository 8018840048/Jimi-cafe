from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("order/", views.order, name="order"),
    path("track/", views.track_order, name="track"),
    path("order/<str:order_no>/", views.order_detail, name="order_detail"),
]
