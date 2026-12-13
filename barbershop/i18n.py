LANGS = [('ru', 'RU'), ('ky', 'KG'), ('en', 'EN')]

TEXTS = {
    'ru': dict(svc='Услуги', team='Барберы', book='Запись', shop='Магазин', cont='Контакты',
               sub='Мужские стрижки, уход за бородой и коллекция парфюма и шампуней', cta='Записаться',
               cur='сом', mins='мин', sv='Услуга', br='Барбер', dt='Дата', tm='Время', nm='Ваше имя', ph='Телефон',
               addr='Адрес доставки', booked='Вы записаны! Ждём вас.', allp='Все', perf='Парфюм', sham='Шампуни',
               add='В корзину', cart='Корзина', tot='Итого', order='Оформить заказ', empty='Пусто',
               done='Заказ принят! Мы свяжемся с вами.', rm='Удалить', hrs='Ежедневно 10:00–20:00',
               addrl='г. Бишкек, ул. Токтогула 100', svc2='Выберите услугу и мастера',
               shop2='Парфюм и шампуни для ухода дома', taken='Это время уже занято',
               past='Нельзя записаться на прошедшую дату', choose='— выберите —'),
    'ky': dict(svc='Кызматтар', team='Барберлер', book='Жазылуу', shop='Дүкөн', cont='Байланыш',
               sub='Эркектер чач кыркуу, сакал кароо жана атыр менен шампундардын коллекциясы', cta='Жазылуу',
               cur='сом', mins='мин', sv='Кызмат', br='Барбер', dt='Дата', tm='Убакыт', nm='Атыңыз', ph='Телефон',
               addr='Жеткирүү дареги', booked='Сиз жазылдыңыз! Күтөбүз.', allp='Баары', perf='Атыр', sham='Шампундар',
               add='Себетке', cart='Себет', tot='Жалпы', order='Заказ берүү', empty='Бош',
               done='Заказ кабыл алынды! Сиз менен байланышабыз.', rm='Өчүрүү', hrs='Күн сайын 10:00–20:00',
               addrl='Бишкек ш., Токтогул көч. 100', svc2='Кызматты жана устатты тандаңыз',
               shop2='Үйдө кам көрүү үчүн атыр жана шампундар', taken='Бул убакыт бош эмес',
               past='Өткөн датага жазылууга болбойт', choose='— тандаңыз —'),
    'en': dict(svc='Services', team='Barbers', book='Booking', shop='Shop', cont='Contact',
               sub='Haircuts, beard care and a collection of perfumes and shampoos', cta='Book now',
               cur='KGS', mins='min', sv='Service', br='Barber', dt='Date', tm='Time', nm='Your name', ph='Phone',
               addr='Delivery address', booked='You are booked! See you.', allp='All', perf='Perfume', sham='Shampoo',
               add='Add to cart', cart='Cart', tot='Total', order='Place order', empty='Empty',
               done='Order placed! We will contact you.', rm='Remove', hrs='Daily 10:00–20:00',
               addrl='100 Toktogul St, Bishkek', svc2='Choose a service and a barber',
               shop2='Perfumes and shampoos for care at home', taken='This time is already taken',
               past='You cannot book a past date', choose='— choose —'),
}

for _l, _v in {
    'ru': dict(back='На главную', close='Закрыть', pick='Выберите время'),
    'ky': dict(back='Башкы бет', close='Жабуу', pick='Убакытты тандаңыз'),
    'en': dict(back='Home', close='Close', pick='Pick a time'),
}.items():
    TEXTS[_l].update(_v)