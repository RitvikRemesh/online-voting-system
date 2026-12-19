import hashlib
import hmac
import os
from datetime import datetime
from unittest.mock import patch

from django.contrib.auth.hashers import make_password
from django.test import TestCase, override_settings
from django.utils import timezone

from apps.login.models import Login
from apps.payment.models import Payment
from apps.request_voting.models import Request
from apps.schedule.models import Schedule
from apps.student.models import Student
from .models import Vote


@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class ElectionTests(TestCase):
    def setUp(self):
        self.now = timezone.make_aware(datetime(2026, 1, 10, 11))
        clock = patch("django.utils.timezone.localtime", return_value=self.now)
        clock.start()
        self.addCleanup(clock.stop)
        self.student = self.person("Voter", "1234567890")
        self.login = Login.objects.create(username=self.student.phone_no, type="student",
                                          password=make_password("secret"), u_id=self.student.pk)
        self.admin = Login.objects.create(username="admin", type="admin",
                                          password=make_password("secret"), u_id=0)
        self.first = self.candidate("A", "1234567891")
        self.second = self.candidate("B", "1234567892")
        self.url = f"/vote/vote/{self.first.pk}"
        Schedule.objects.create(date=self.now.date(), starting_time="10:00", ending_time="12:00")
        self.sign_in(self.login)

    def person(self, name, phone):
        return Student.objects.create(name=name, phone_no=phone, departmentl="Commerce", year="UG 1st Year")

    def candidate(self, name, phone):
        return Request.objects.create(student=self.person(name, phone), status="Approved",
                                      position="chairman", payment_status="Paid",
                                      date_of_submission=self.now.date(), time_of_submission=self.now.time())

    def sign_in(self, account):
        session = self.client.session
        session["auth_hash"] = account.session_hash()
        session.update({"role": account.type, "account": account.pk, "u_id": account.u_id})
        session.save()

    @patch("apps.login.views.send_code", return_value=True)
    def test_otp_required_once(self, send):
        self.client.post("/login/login/", {"unm": self.login.username, "psw": "secret"})
        self.assertNotIn("u_id", self.client.session)
        self.assertEqual(self.client.post(self.url).status_code, 302)
        self.assertFalse(Vote.objects.exists())
        self.client.post("/login/otp/", {"otp": send.call_args.args[1]})
        self.assertEqual(self.client.session["role"], "student")
        self.assertNotIn("challenge", self.client.session)
        self.client.post("/login/logout/")
        self.assertNotIn("account", self.client.session)

    @patch("apps.login.views.send_code", return_value=True)
    def test_expired_code(self, send):
        self.client.post("/login/login/", {"unm": self.login.username, "psw": "secret"})
        session = self.client.session
        challenge = session["challenge"]
        challenge[3] = 1
        session["challenge"] = challenge
        session.save()
        self.client.post("/login/otp/", {"otp": send.call_args.args[1]})
        self.assertNotIn("account", self.client.session)

    def test_roles(self):
        self.assertEqual(self.client.get("/student/student/").status_code, 403)
        self.sign_in(self.admin)
        self.assertEqual(self.client.post(self.url).status_code, 403)
        self.assertEqual(self.client.get("/request_voting/approve/1").status_code, 405)

    def test_registration_and_edit(self):
        self.sign_in(self.admin)
        data = dict(txt="New", dte="2000-01-01", phone="1234567899", dept="Commerce",
                    gender="female", year="UG 1st Year", password="Election-demo-876")
        data["class"] = "BBA"
        self.assertEqual(self.client.post("/student/student/", data).status_code, 302)
        student = Student.objects.get(phone_no=data["phone"])
        self.assertEqual(self.client.post("/student/student/", data).status_code, 400)
        url = f"/student/update/{student.pk}"
        self.assertContains(self.client.get(url), "selected")
        data.update(phone="1234567898", password="")
        self.assertEqual(self.client.post(url, data).status_code, 302)
        self.assertTrue(Login.objects.filter(username=data["phone"], u_id=student.pk).exists())

    def test_student_pages(self):
        for path in ("temp/student/", "request_voting/request/", "request_voting/position/",
                     "request_voting/cdv/18", "request_voting/view/", "vote/stdview/", "schedule/view/"):
            with self.subTest(path=path):
                self.assertEqual(self.client.get("/"+path).status_code, 200)

    def test_admin_pages(self):
        self.sign_in(self.admin)
        for path in ("temp/admin/", "request_voting/mng%20request/", "student/student/",
                     "student/mng%20student/", "vote/cat/", "schedule/schedule/"):
            with self.subTest(path=path):
                self.assertEqual(self.client.get("/"+path).status_code, 200)

    def test_closed_ballot(self):
        Schedule.objects.update(ending_time="11:00")
        self.assertEqual(self.client.post(self.url).status_code, 403)
        self.assertFalse(Vote.objects.exists())

    def test_ineligible_ballot(self):
        Request.objects.update(position="Computer science rep")
        self.assertEqual(self.client.post(self.url).status_code, 403)
        self.assertEqual(self.client.get("/request_voting/cdv/999").status_code, 404)

    def test_candidate_status(self):
        Request.objects.update(status="pending")
        self.assertEqual(self.client.post(self.url).status_code, 404)
        Request.objects.update(status="Approved", payment_status="Pending")
        self.assertEqual(self.client.post(self.url).status_code, 404)

    def test_duplicate_and_counts(self):
        self.assertContains(self.client.get(self.url), "chairman")
        self.assertEqual(self.client.post(self.url).status_code, 302)
        self.assertEqual(self.client.post(f"/vote/vote/{self.second.pk}").status_code, 409)
        self.assertEqual(Vote.objects.count(), 1)
        self.assertContains(self.client.get("/vote/stdview/"), "100.0%")

    def test_application_scope(self):
        self.assertEqual(self.client.post("/request_voting/pay/1").status_code, 404)
        self.assertEqual(self.client.post("/request_voting/request/", {"position": "fake"}).status_code, 400)
        for _ in range(2):
            self.client.post("/request_voting/request/", {"position": "first year ug rep"})
        application = Request.objects.get(student=self.student)
        self.sign_in(self.admin)
        self.assertEqual(self.client.post(f"/request_voting/approve/{application.pk}").status_code, 400)

    @patch.dict(os.environ, RAZORPAY_KEY_ID="test", RAZORPAY_KEY_SECRET="key")
    @patch("apps.paymentrazor.views.gateway")
    def test_payment_and_approval(self, gateway):
        self.client.post("/request_voting/request/", {"position": "chairman"})
        application = Request.objects.get(student=self.student)
        self.client.post(f"/request_voting/pay/{application.pk}")
        url = "/payrazor/payment-form/"
        gateway.return_value = {"id": "order_1"}
        self.assertContains(self.client.get(url), "order_1")
        data = {"payment_id": "pay_1", "signature": "bad"}
        self.assertEqual(self.client.post(url, data).status_code, 400)
        data["signature"] = hmac.new(b"key", b"order_1|pay_1", hashlib.sha256).hexdigest()
        gateway.return_value = dict(order_id="order_1", id="pay_1", amount=1, currency="INR", status="captured")
        self.assertEqual(self.client.post(url, data).status_code, 400)
        self.assertFalse(Payment.objects.exists())
        gateway.return_value["amount"] = 50000
        for _ in range(2):
            self.assertEqual(self.client.post(url, data).status_code, 302)
        self.assertEqual(Payment.objects.count(), 1)
        self.sign_in(self.admin)
        self.assertEqual(self.client.post(f"/request_voting/approve/{application.pk}").status_code, 302)
        application.refresh_from_db()
        self.assertEqual(application.status, "Approved")

    def test_text_form_validation(self):
        for url in ("/complaint_and_replay/complaint/", "/feedback/feedback/"):
            self.assertEqual(self.client.post(url, {"name": " "}).status_code, 400)
            self.assertEqual(self.client.post(url, {"name": "Test"}).status_code, 302)
        self.sign_in(self.admin)
        self.assertEqual(self.client.post("/rules/rules/", {"RULE": "a"*46}).status_code, 400)
        self.assertEqual(self.client.post("/complaint_and_replay/reply/999", {"name": "ok"}).status_code, 404)

    def test_invalid_schedule(self):
        self.sign_in(self.admin)
        data = {"time": "11:00", "etime": "10:00", "dte": "2026-02-01"}
        self.assertEqual(self.client.post("/schedule/schedule/", data).status_code, 400)
        self.assertEqual(Schedule.objects.count(), 1)

    def test_password_change_revokes_voting_session(self):
        self.login.password = make_password("new secret")
        self.login.save()
        self.assertRedirects(self.client.post(self.url), "/login/login/")
        self.assertNotIn("account", self.client.session)
        self.assertFalse(Vote.objects.exists())

    @patch("apps.login.views.send_code", return_value=True)
    def test_password_change_revokes_pending_code(self, send):
        self.client.post("/login/login/", {"unm": self.login.username, "psw": "secret"})
        self.login.password = make_password("new secret")
        self.login.save()
        self.assertRedirects(self.client.post("/login/otp/", {"otp": send.call_args.args[1]}),
                             "/login/login/")
        self.assertNotIn("account", self.client.session)
        self.assertNotIn("challenge", self.client.session)

    def test_empty_candidate_list(self):
        self.assertContains(self.client.get("/request_voting/cdv/1"), "No approved candidates")
