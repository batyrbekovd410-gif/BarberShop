from datetime import date

from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.views.decorators.http import require_POST

from .forms import BookingForm, OrderForm
from .i18n import LANGS, TEXTS
from .models import SLOTS, Barber, Booking, OrderItem, Product, Service
from .notify import send_telegram
from . import models as shop_models


def get_lang(request):
    return request.session.get('lang', 'ru')

def delete_expired_bookings():
    @staff_member_required(login_url='/admin/login/')
    def bookings(request):
        delete_expired_bookings()
        items = list(Booking.objects.select_related('service', 'barber').order_by('date', 'time'))
        arrived = set(shop_models.ArrivedBooking.objects.values_list('booking_id', flat=True))
        for b in items:
            b.arrived = b.pk in arrived
        return render(request, 'bookings.html', {'bookings': items})

    @staff_member_required(login_url='/admin/login/')
    @require_POST
    def booking_arrived(request, pk):
        Booking.objects.filter(pk=pk).delete()
        return redirect('bookings')

def loc(qs, lang, *fields):
    """Добавляет объектам атрибуты l_<поле> на выбранном языке."""
    out = list(qs)
    for o in out:
        for f in fields:
            setattr(o, 'l_' + f, getattr(o, f'{f}_{lang}', '') or getattr(o, f'{f}_ru'))
    return out


def ctx(request, **extra):
    lang = get_lang(request)
    return {'lang': lang, 'langs': LANGS, 't': TEXTS[lang],
            'cart_count': sum(request.session.get('cart', {}).values()), **extra}


# ---------- страницы ----------
def index(request):
    delete_expired_bookings()
    lang = get_lang(request)
    form = BookingForm(request.POST or None, lang=lang, initial={'date': date.today()})
    if request.method == 'POST' and form.is_valid():
        b = form.save()
        send_telegram(f'💈 Новая запись\n{b.client_name}, {b.phone}\n'
                      f'{b.service.name_ru} — {b.barber}\n{b.date} {b.time}')
        messages.success(request, '✅ ' + TEXTS[lang]['booked'] + f' {b.date} {b.time}')
        return redirect(reverse('index') + '#book')
    return render(request, 'index.html', ctx(
        request, form=form, slots=SLOTS,
        services=loc(Service.objects.all(), lang, 'name'),
        barbers=loc(Barber.objects.all(), lang, 'about')))


def shop(request):
    lang = get_lang(request)
    products = loc(Product.objects.filter(is_active=True), lang, 'desc')
    return render(request, 'shop.html', ctx(request, products=products))


def set_lang(request, code):
    if code in TEXTS:
        request.session['lang'] = code
    return redirect(request.META.get('HTTP_REFERER') or 'index')


# ---------- API (JSON) ----------
def slots(request):
    """Занятое время у барбера на дату — для блокировки слотов."""
    try:
        d = date.fromisoformat(request.GET.get('date', ''))
        taken = Booking.objects.filter(barber_id=int(request.GET.get('barber', 0)), date=d)
        return JsonResponse({'taken': list(taken.values_list('time', flat=True))})
    except ValueError:
        return JsonResponse({'taken': []})


def cart_items(request):
    cart = request.session.get('cart', {})
    items = [{'p': p, 'qty': cart[str(p.pk)], 'sum': p.price * cart[str(p.pk)]}
             for p in Product.objects.filter(pk__in=cart.keys())]
    return items, sum(i['sum'] for i in items)


def cart_data(request):
    items, total = cart_items(request)
    return {'items': [{'id': i['p'].pk, 'name': i['p'].name, 'price': i['p'].price, 'qty': i['qty']}
                      for i in items],
            'total': total, 'count': sum(i['qty'] for i in items)}


def api_cart(request):
    return JsonResponse(cart_data(request))


@require_POST
def api_cart_add(request, pk):
    get_object_or_404(Product, pk=pk, is_active=True)
    cart = request.session.get('cart', {})
    cart[str(pk)] = cart.get(str(pk), 0) + 1
    request.session['cart'] = cart
    return JsonResponse(cart_data(request))


@require_POST
def api_cart_dec(request, pk):
    cart = request.session.get('cart', {})
    if cart.get(str(pk), 0) > 1:
        cart[str(pk)] -= 1
    else:
        cart.pop(str(pk), None)
    request.session['cart'] = cart
    return JsonResponse(cart_data(request))


@require_POST
def api_order(request):
    t = TEXTS[get_lang(request)]
    items, total = cart_items(request)
    form = OrderForm(request.POST)
    if not items or not form.is_valid():
        return JsonResponse({'ok': False, 'error': t['empty'] if not items else t['nm'] + ' / ' + t['ph'] + ' / ' + t['addr']})
    order = form.save(commit=False)
    order.total = total
    order.save()
    for i in items:
        OrderItem.objects.create(order=order, product=i['p'], name=i['p'].name, price=i['p'].price, qty=i['qty'])
    lines = '\n'.join(f"{i['p'].name} × {i['qty']}" for i in items)
    send_telegram(f'🛍 Новый заказ #{order.pk}\n{order.name}, {order.phone}\n{order.address}\n{lines}\nИтого: {total} сом')
    request.session['cart'] = {}
    return JsonResponse({'ok': True, 'msg': '✅ ' + t['done']})

@staff_member_required(login_url='/admin/login/')
def bookings(request):
    @staff_member_required(login_url='/admin/login/')
    def bookings(request):
        delete_expired_bookings()
        items = Booking.objects.select_related('service', 'barber').order_by('-created')
        return render(request, 'bookings.html', {'bookings': items})
    items = Booking.objects.select_related('service', 'barber').order_by('-created')
    return render(request, 'bookings.html', {'bookings': items})

@staff_member_required(login_url='/admin/login/')
def orders(request):
    Model = getattr(shop_models, 'Order', None) or shop_models.OrderItem
    sent_ids = set(shop_models.SentOrder.objects.values_list('order_id', flat=True))
    rows = []
    for obj in Model.objects.all().order_by('-pk'):
        fields = []
        for f in Model._meta.concrete_fields:
            if f.primary_key:
                continue
            value = getattr(obj, f.name)
            if value in (None, ''):
                continue
            fields.append((f.verbose_name, value))
        items = []
        for rel in Model._meta.related_objects:
            if rel.one_to_many:
                related = getattr(obj, rel.get_accessor_name()).all()
                items += [str(i) for i in related]
        rows.append({
            'id': obj.pk,
            'fields': fields,
            'items': items,
            'sent': obj.pk in sent_ids,
        })
    return render(request, 'zakazy.html', {'rows': rows})


@staff_member_required(login_url='/admin/login/')
@require_POST
def order_sent(request, pk):
    obj, created = shop_models.SentOrder.objects.get_or_create(order_id=pk)
    if not created:
        obj.delete()  # повторное нажатие снимает отметку
    return redirect('orders')
@staff_member_required(login_url='/admin/login/')
@require_POST
def booking_arrived(request, pk):
    obj, created = shop_models.ArrivedBooking.objects.get_or_create(booking_id=pk)
    if not created:
        obj.delete()  # повторное нажатие снимает отметку
    return redirect('bookings')