from datetime import date

from django import forms

from .i18n import TEXTS
from .models import Booking, Order


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['service', 'barber', 'date', 'time', 'client_name', 'phone']
        widgets = {'date': forms.DateInput(attrs={'type': 'date'}),
                   'phone': forms.TextInput(attrs={'type': 'tel'})}

    def __init__(self, *args, lang='ru', **kwargs):
        super().__init__(*args, **kwargs)
        self.lang = lang
        self.fields['service'].label_from_instance = lambda s: f'{s.name(lang)} — {s.price} {TEXTS[lang]["cur"]}'
        self.fields['date'].widget.attrs['min'] = date.today().isoformat()

    def validate_unique(self):  # своя проверка в clean()
        pass

    def clean(self):
        d = super().clean()
        t = TEXTS[self.lang]
        if d.get('date') and d['date'] < date.today():
            raise forms.ValidationError(t['past'])
        if all(d.get(k) for k in ('barber', 'date', 'time')) and Booking.objects.filter(
                barber=d['barber'], date=d['date'], time=d['time']).exists():
            raise forms.ValidationError(t['taken'])
        return d


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['name', 'phone', 'address']
        widgets = {'phone': forms.TextInput(attrs={'type': 'tel'})}