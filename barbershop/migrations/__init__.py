from django.core.management.base import BaseCommand

from barbershop.models import Barber, Product, Service


class Command(BaseCommand):
    help = 'Заполнить сайт демо-данными: услуги, барберы, товары'

    def handle(self, *args, **opts):
        for e, ru, ky, en, p, m in [
            ('✂️', 'Мужская стрижка', 'Эркектер чач кыркуу', 'Haircut', 600, 45),
            ('🧔', 'Оформление бороды', 'Сакал кооздоо', 'Beard trim', 400, 30),
            ('💈', 'Стрижка + борода', 'Чач + сакал', 'Haircut + beard', 900, 75),
            ('🪒', 'Королевское бритьё', 'Падышалык кырынуу', 'Royal shave', 500, 40)]:
            Service.objects.get_or_create(name_ru=ru, defaults=dict(
                emoji=e, name_ky=ky, name_en=en, price=p, minutes=m))

        for n, ru, ky, en in [
            ('Азамат', '10 лет опыта, классика', '10 жыл тажрыйба, классика', '10 yrs, classic cuts'),
            ('Тимур', 'Фейды и современные стили', 'Фейд жана заманбап стилдер', 'Fades and modern styles'),
            ('Эрлан', 'Борода и бритьё', 'Сакал жана кырынуу', 'Beard and shave')]:
            Barber.objects.get_or_create(name=n, defaults=dict(about_ru=ru, about_ky=ky, about_en=en))

        P = [  # название, категория, цена, объём, описание ru/ky/en, фото
            ('Oud Noir', 'perfume', 4800, '50 ml', 'Глубокий древесный аромат', 'Терең жыгач жыты', 'Deep woody scent', ''),
            ('Cedar & Amber', 'perfume', 4200, '50 ml', 'Кедр и янтарь', 'Кедр жана янтарь', 'Cedar and amber', ''),
            ('Citrus Fresh', 'perfume', 3600, '100 ml', 'Свежий цитрус', 'Таза цитрус', 'Fresh citrus', ''),
            ('Sea Breeze', 'perfume', 3900, '100 ml', 'Морская свежесть', 'Деңиз жели', 'Sea freshness', ''),
            ('Fresh Nine', 'shampoo', 890, 'Perfume Shampoo', 'Парфюмированный шампунь с цветочным ароматом',
             'Гүл жыттуу атырдуу шампунь', 'Perfume shampoo with a floral scent', 'products/fresh_nine.jpg'),
            ('Kaoyo', 'shampoo', 950, 'Perfume Shampoo', 'Парфюмированный шампунь для всех типов волос',
             'Чачтын бардык түрүнө атырдуу шампунь', 'Perfume shampoo for all hair types', 'products/kaoyo.jpg'),
            ('Repair Perfume', 'shampoo', 990, 'Repair Shampoo', 'Восстанавливающий парфюмированный шампунь',
             'Калыбына келтирүүчү атырдуу шампунь', 'Repairing perfume shampoo', 'products/repair_perfume.jpg'),
        ]
        for n, c, p, v, ru, ky, en, img in P:
            Product.objects.get_or_create(name=n, defaults=dict(
                category=c, price=p, volume=v, desc_ru=ru, desc_ky=ky, desc_en=en, image=img,
                emoji='🧼' if c == 'shampoo' else '🧴'))
        self.stdout.write(self.style.SUCCESS('Готово: демо-данные добавлены'))