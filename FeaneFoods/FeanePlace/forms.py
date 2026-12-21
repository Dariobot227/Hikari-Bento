from django import forms
from django.utils import timezone

from .models import Reservation


class Reservationform(forms.ModelForm):
    """Validate and render the fields used by both booking forms."""

    class Meta:
        model = Reservation
        fields = ["name", "phonenumber", "email", "date", "time", "guests"]
        widgets = {
            "name": forms.TextInput(attrs={"autocomplete": "name"}),
            "phonenumber": forms.TextInput(attrs={"type": "tel", "autocomplete": "tel"}),
            "email": forms.EmailInput(attrs={"autocomplete": "email"}),
            "date": forms.DateInput(attrs={"type": "date"}),
            "time": forms.TimeInput(attrs={"type": "time"}),
            "guests": forms.NumberInput(attrs={"min": 1, "max": 50}),
        }

    def clean_date(self):
        booking_date = self.cleaned_data["date"]
        if booking_date < timezone.localdate():
            raise forms.ValidationError("Please choose today or a future date.")
        return booking_date


class Reservationpageform(Reservationform):
    """Booking-page form; shares validation with the home-page form."""
