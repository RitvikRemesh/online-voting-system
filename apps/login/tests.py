from django.contrib.auth.hashers import make_password
from django.test import Client, TestCase

from .models import Login


class LoginPageTests(TestCase):
    def test_form_and_invalid_credentials(self):
        page = self.client.get("/login/login/")
        self.assertContains(page, 'name="unm"', count=1)
        self.assertContains(page, 'name="psw"', count=1)
        self.assertContains(page, 'name="viewport"')
        self.assertContains(page, "required", count=2)
        result = self.client.post("/login/login/", {"unm": "unknown", "psw": "incorrect"})
        self.assertContains(result, '<p role="alert">Invalid login details.</p>', html=True)
        self.assertNotIn("account", self.client.session)

    def test_admin_login_with_csrf(self):
        Login.objects.create(username="election-admin", type="admin", u_id=0,
                             password=make_password("test-password"))
        client = Client(enforce_csrf_checks=True)
        client.get("/login/login/")
        result = client.post("/login/login/", {
            "unm": "election-admin",
            "psw": "test-password",
            "csrfmiddlewaretoken": client.cookies["csrftoken"].value,
        })
        self.assertRedirects(result, "/temp/admin/")
