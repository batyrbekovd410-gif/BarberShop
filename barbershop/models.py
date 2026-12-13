from django.db import models

SLOTS = [f"{h:02d}:{m:02d}" for h in range(10, 20) for m in (0, 30)] # 10:00 ... 19:00


class Service(models.Model):
    emoji = models.CharField('Иконка', max_length=4, default='✂️')
    name_ru = models.CharField('Название (RU)', max_length=100)
    name_ky = models.CharField('Название (KG)', max_length=100, blank=True)
    name_en = models.CharField('Название (EN)', max_length=100, blank=True)
    price = models.PositiveIntegerField('Цена, сом')
    minutes = models.PositiveIntegerField('Минут', default=45)

    class Meta:
        verbose_name, verbose_name_plural = 'Услуга', 'Услуги'

    def name(self, lang='ru'):
        return getattr(self, f'name_{lang}', '') or self.name_ru

    def __str__(self):
        return self.name_ru


class Barber(models.Model):
    name = models.CharField('Имя', max_length=100)
    about_ru = models.CharField('О мастере (RU)', max_length=200, blank=True)
    about_ky = models.CharField('О мастере (KG)', max_length=200, blank=True)
    about_en = models.CharField('О мастере (EN)', max_length=200, blank=True)

    class Meta:
        verbose_name, verbose_name_plural = 'Барбер', 'Барберы'

    def __str__(self):
        return self.name


class Product(models.Model):
    CATS = [('perfume', 'Парфюм'), ('shampoo', 'Шампунь')]
    name = models.CharField('Название', max_length=100)
    category = models.CharField('Категория', max_length=10, choices=CATS)
    desc_ru = models.TextField('Описание (RU)', blank=True)
    desc_ky = models.TextField('Описание (KG)', blank=True)
    desc_en = models.TextField('Описание (EN)', blank=True)
    volume = models.CharField('Объём', max_length=30, blank=True)
    price = models.PositiveIntegerField('Цена, сом')
    image = models.ImageField('Фото', upload_to='products/', blank=True)
    emoji = models.CharField('Иконка (если нет фото)', max_length=4, default='🧴')
    is_active = models.BooleanField('Показывать', default=True)

    class Meta:
        ordering = ['id']
        verbose_name, verbose_name_plural = 'Товар', 'Товары'

    def __str__(self):
        return self.name


class Booking(models.Model):
    service = models.ForeignKey(Service, on_delete=models.PROTECT, verbose_name='Услуга')
    barber = models.ForeignKey(Barber, on_delete=models.PROTECT, verbose_name='Барбер')
    date = models.DateField('Дата')
    time = models.CharField('Время', max_length=5, choices=[(s, s) for s in SLOTS])
    client_name = models.CharField('Имя клиента', max_length=100)
    phone = models.CharField('Телефон', max_length=30)
    confirmed = models.BooleanField('Подтверждено', default=False)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('barber', 'date', 'time')
        ordering = ['-date', 'time']
        verbose_name, verbose_name_plural = 'Запись', 'Записи'

    def __str__(self):
        return f'{self.date} {self.time} — {self.client_name}'


class Order(models.Model):
    STATUS = [('new', 'Новый'), ('paid', 'Оплачен'), ('done', 'Выдан')]
    name = models.CharField('Имя', max_length=100)
    phone = models.CharField('Телефон', max_length=30)
    address = models.CharField('Адрес', max_length=200)
    total = models.PositiveIntegerField('Сумма', default=0)
    status = models.CharField('Статус', max_length=5, choices=STATUS, default='new')
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created']
        verbose_name, verbose_name_plural = 'Заказ', 'Заказы'

    def __str__(self):
        return f'Заказ #{self.pk}'


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, null=True, on_delete=models.SET_NULL)
    name = models.CharField(max_length=100)
    price = models.PositiveIntegerField()
    qty = models.PositiveIntegerField(default=1)

    class SentOrder(models.Model):
        order_id = models.PositiveIntegerField(unique=True)
        sent_at = models.DateTimeField(auto_now_add=True)

        def __str__(self):
            return f"Заказ №{self.order_id} отправлен"

class SentOrder(models.Model):
    order_id = models.PositiveIntegerField(unique=True)
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Заказ №{self.order_id} отправлен"
class ArrivedBooking(models.Model):
    booking_id = models.PositiveIntegerField(unique=True)
    arrived_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Запись №{self.booking_id}: клиент пришёл"