from django.db import models
from apps.student.models import Student
# Create your models here.

class Request(models.Model):
    request_id = models.AutoField(primary_key=True)
    # student_id = models.IntegerField()
    student=models.ForeignKey(Student, on_delete=models.CASCADE)
    status = models.CharField(max_length=45)
    position = models.CharField(max_length=45)
    order_id = models.CharField(max_length=80, null=True, unique=True)
    payment_status = models.CharField(max_length=45)
    date_of_submission = models.DateField()
    time_of_submission = models.TimeField()

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["student"], name="one_candidacy_per_student"),
        ]
        db_table = 'request'
