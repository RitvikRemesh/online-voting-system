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

    def test_student_actions(self):
        page = render_to_string("temp/student.html")
        self.assertIn('href="/request_voting/position/"', page)
        self.assertIn('href="/vote/stdview/#oo"', page)
        self.assertNotIn("/student/mng", page)

    def test_admin_actions(self):
        page = render_to_string("temp/admin.html")
        self.assertIn('href="/schedule/schedule/"', page)
        self.assertIn('href="/student/mng%20student/"', page)
        self.assertNotIn("/request_voting/position/", page)

    def test_dashboard_links_resolve(self):
        for role in ("admin", "student"):
            page = render_to_string(f"temp/{role}.html")
            for href in re.findall(r'<a [^>]*href="([^"]+)"', page):
                with self.subTest(role=role, href=href):
                    if href.startswith("#"):
                        self.assertIn(f'id="{href[1:]}"', page)
                    else:
                        resolve(unquote(urlsplit(href).path))

    def test_dashboard_logout(self):
        for role in ("admin", "student"):
            request = RequestFactory().get(f"/temp/{role}/")
            page = render_to_string(f"temp/{role}.html", request=request)
            self.assertEqual(page.count('method="post" action="/login/logout/"'), 1)
            self.assertIn('name="csrfmiddlewaretoken"', page)

    def test_verification_form(self):
        page = render_to_string("login/otp.html", {"invalid": True})
        self.assertIn('autocomplete="one-time-code"', page)
        self.assertIn('name="otp"', page)
        self.assertIn('role="alert"', page)
        self.assertIn('href="/login/login/"', page)
