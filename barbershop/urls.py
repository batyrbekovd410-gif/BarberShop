from django.urls import path
from . import views


urlpatterns = [
    path('zakazy/<int:pk>/otpravleno/', views.order_sent, name='order_sent'),
    path('', views.index, name='index'),
    path('zapisi/', views.bookings, name='bookings'),
    path('', views.index, name='index'),
    path('shop/', views.shop, name='shop'),
    path('lang/<str:code>/', views.set_lang, name='set_lang'),
    path('zapisi/<int:pk>/prishel/', views.booking_arrived, name='booking_arrived'),
    path('api/slots/', views.slots, name='slots'),
    path('api/cart/', views.api_cart, name='api_cart'),
    path('api/cart/add/<int:pk>/', views.api_cart_add, name='api_cart_add'),
    path('api/cart/dec/<int:pk>/', views.api_cart_dec, name='api_cart_dec'),
    path('api/order/', views.api_order, name='api_order'),
    path('zakazy/', views.orders, name='orders'),
    path('zakazy/<int:pk>/otpravleno/', views.order_sent, name='order_sent'),
]