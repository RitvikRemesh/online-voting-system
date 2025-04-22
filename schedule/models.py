from django.db import models

# Create your models here.
class Schedule(models.Model):
    schedule_id = models.AutoField(primary_key=True)
    date = models.DateField()
    starting_time = models.TimeField()
    ending_time = models.TimeField()

    class Meta:
        managed = False
        db_table = 'schedule'



