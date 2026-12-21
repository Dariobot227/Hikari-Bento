from datetime import date, time, timedelta

from django.test import TestCase
from django.urls import reverse

from .models import Category, MenuItem, Reservation


class RestaurantPagesTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Burgers", slug="burgers")
        MenuItem.objects.create(
            name="Hikari Burger",
            price="12.50",
            category=self.category,
            description="A grilled burger with fresh vegetables.",
            is_available=True,
        )

    def test_home_page_loads_without_false_success_message(self):
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, "Data saved successfully!")

    def test_menu_search_filters_by_name(self):
        response = self.client.get(reverse("menu"), {"q": "Hikari"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Hikari Burger")

    def test_menu_search_has_clear_empty_state(self):
        response = self.client.get(reverse("menu"), {"q": "not-a-real-dish"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No menu items found")

    def test_valid_reservation_is_saved(self):
        tomorrow = date.today() + timedelta(days=1)
        response = self.client.post(
            reverse("book"),
            {
                "name": "Test Guest",
                "phonenumber": "+254700000000",
                "email": "guest@example.com",
                "date": tomorrow.isoformat(),
                "time": time(18, 30).strftime("%H:%M"),
                "guests": 2,
            },
        )
        self.assertRedirects(response, reverse("index"))
        self.assertEqual(Reservation.objects.count(), 1)
        self.assertEqual(Reservation.objects.first().name, "Test Guest")
