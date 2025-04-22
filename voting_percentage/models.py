from django.db import models

# Create your models here.
class Percentage(models.Model):
    percentage_id = models.AutoField(primary_key=True)
    position = models.CharField(max_length=50)
    total_votes = models.CharField(max_length=45)
    percentage = models.CharField(db_column='Percentage', max_length=50)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'percentage'

