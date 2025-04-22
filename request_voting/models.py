from django.db import models
from student.models import Student
# Create your models here.

class Request(models.Model):
    request_id = models.AutoField(primary_key=True)
    # student_id = models.IntegerField()
    student=models.ForeignKey(Student, on_delete=models.CASCADE)
    status = models.CharField(max_length=45)
    position = models.CharField(max_length=45)
    payment_status = models.CharField(max_length=45)
    date_of_submission = models.DateField()
    time_of_submission = models.TimeField()

    class Meta:
        managed = False
        db_table = 'request'
