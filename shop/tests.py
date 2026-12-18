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
