from django.test import TestCase, Client
from django.urls import reverse


class ShopURLTests(TestCase):
    """Basic sanity checks for the shop app's URL patterns.

    The tests ensure that each named route resolves to the expected path and
    that a GET request returns an HTTP 200 response. This guards against
    accidental view deletions or URL mismatches.
    """

    def setUp(self):
        self.client = Client()

    def _assert_url_ok(self, name, kwargs=None):
        """Helper to reverse a URL name and assert a 200 response.

        Args:
            name (str): The URL pattern name.
            kwargs (dict, optional): URL parameters for reverse().
        """
        url = reverse(name, kwargs=kwargs) if kwargs else reverse(name)
        response = self.client.get(url)
        self.assertEqual(
            response.status_code,
            200,
            msg=f"GET {url} (named '{name}') returned {response.status_code}, expected 200",
        )

    def test_home_page(self):
        self._assert_url_ok("ShopHome")

    def test_about_page(self):
        self._assert_url_ok("About Us")

    def test_contact_page(self):
        self._assert_url_ok("Contact Us")

    def test_tracker_page(self):
        self._assert_url_ok("Tracking Status")

    def test_search_page(self):
        self._assert_url_ok("Search")

    def test_checkout_page(self):
        self._assert_url_ok("Checkout")

import json
from datetime import date
from .models import Product, Orders, OrderUpdate

class ShopFunctionalTests(TestCase):
    def setUp(self):
        self.product = Product.objects.create(product_name="Test laptop", category="Electronics", price=1000, desc="Example", pub_date=date.today())
        self.form = {"name": "Test User", "email": "test@example.invalid", "address1": "Test address", "city": "Indore", "state": "MP", "zip_code": "452001", "phone": "0000000000", "itemsJson": json.dumps({f"pr{self.product.pk}":[2,"tampered name",1]})}

    def test_product_view(self):
        self.assertContains(self.client.get(f"/shop/products/{self.product.pk}"), "Test laptop")
        self.assertEqual(self.client.get("/shop/products/999999").status_code, 404)

    def test_search(self):
        self.assertContains(self.client.get("/shop/search/?q=laptop"), "Test laptop")
        self.assertNotContains(self.client.get("/shop/search/?q=missing"), "Test laptop")

    def test_checkout_uses_database_prices_and_tracking(self):
        response = self.client.post("/shop/checkout/", self.form)
        self.assertEqual(response.status_code, 200)
        order = Orders.objects.get()
        self.assertEqual(json.loads(order.items_json)[f"pr{self.product.pk}"], [2, "Test laptop", 1000])
        self.assertEqual(OrderUpdate.objects.filter(order_id=order.order_id).count(), 1)
        response = self.client.post("/shop/tracker/", {"orderId":order.order_id,"email":self.form["email"]})
        self.assertEqual(response.json()["updates"][0]["update_desc"], "The order has been placed")
        self.assertEqual(self.client.post("/shop/tracker/", {"orderId":order.order_id,"email":"wrong@example.invalid"}).status_code, 404)

    def test_empty_cart_rejected(self):
        self.form["itemsJson"] = "{}"
        self.assertEqual(self.client.post("/shop/checkout/",self.form).status_code,400)
        self.assertFalse(Orders.objects.exists())
