import re
from urllib.parse import unquote, urlsplit

from django.template.loader import render_to_string
from django.test import RequestFactory, SimpleTestCase
from django.urls import resolve


class PortalTests(SimpleTestCase):
    def test_public_routes_share_the_voting_guide(self):
        for path in ("/", "/temp/home/", "/temp/main/"):
            with self.subTest(path=path):
                page = self.client.get(path)
                self.assertContains(page, "Sign in to vote")
                self.assertContains(page, "Review the election")
                self.assertContains(page, 'href="/login/login/"')
