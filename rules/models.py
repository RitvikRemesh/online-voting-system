from django.db import models

# Create your models here.
class Rules(models.Model):
    rules_id = models.AutoField(primary_key=True)
    rules = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'rules'
