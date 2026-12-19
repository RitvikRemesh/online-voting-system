from django.db import models
from django.utils.crypto import salted_hmac

# Create your models here.

class Login(models.Model):
    login_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=45, unique=True)
    password = models.CharField(max_length=128)
    type = models.CharField(max_length=45)
    u_id = models.IntegerField()

    def session_hash(self):
        credentials = f"{self.pk}:{self.u_id}:{self.type}:{self.username}:{self.password}"
        return salted_hmac("login.session", credentials, algorithm="sha256").hexdigest()

    class Meta:
        db_table = 'login'
