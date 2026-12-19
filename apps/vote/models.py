from django.db import models
from apps.student.models import Student
from apps.request_voting.models import Request
# Create your models here.
class Vote(models.Model):
    vote_id = models.AutoField(primary_key=True)
    # student_id = models.IntegerField()
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    vote = models.CharField(max_length=45)
    # request_id = models.IntegerField()
    request=models.ForeignKey(Request,on_delete=models.CASCADE)
    vpost = models.CharField(max_length=45)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["student", "vpost"], name="one_vote_per_position"),
        ]
        db_table = 'vote'
