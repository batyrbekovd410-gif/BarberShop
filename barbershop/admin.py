from django.contrib import admin
from django.utils.html import format_html

from .models import Barber, Booking, Order, OrderItem, Product, Service

admin.site.site_header = 'AibaPeri — админ-панель'


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('emoji', 'name_ru', 'price', 'minutes')
    list_editable = ('price', 'minutes')


@admin.register(Barber)
class BarberAdmin(admin.ModelAdmin):
    list_display = ('name', 'about_ru')


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('thumb', 'name', 'category', 'price', 'is_active')
    list_editable = ('price', 'is_active')
    list_filter = ('category', 'is_active')
    search_fields = ('name',)

    @admin.display(description='Фото')
    def thumb(self, o):
        return format_html('<img src="{}" height="44">', o.image.url) if o.image else '—'


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('date', 'time', 'barber', 'service', 'client_name', 'phone', 'confirmed')
    list_editable = ('confirmed',)
    list_filter = ('date', 'barber', 'confirmed')
    search_fields = ('client_name', 'phone')
    date_hierarchy = 'date'


class ItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('name', 'price', 'qty')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'phone', 'total', 'status', 'created')
    list_editable = ('status',)
    list_filter = ('status',)
    inlines = [ItemInline]