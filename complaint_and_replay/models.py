from django.db import models
from student.models import Student
class ComplaintAndReply(models.Model):
    complaint_id = models.AutoField(primary_key=True)
    # student_id = models.IntegerField()
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    complaint = models.CharField(max_length=45)
    reply = models.CharField(max_length=45)
    date = models.DateField()
    time = models.TimeField()

    class Meta:
        managed = False
        db_table = 'complaint_and_reply'


