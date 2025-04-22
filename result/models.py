from django.db import models
from request_voting.models import Request
from vote.models import Vote
# Create your models here.
class Result(models.Model):
    result_id = models.AutoField(primary_key=True)
    result = models.CharField(max_length=45)
    # request_id = models.IntegerField()
    request=models.ForeignKey(Request,on_delete=models.CASCADE)
    # vote_id = models.IntegerField()
    vote=models.ForeignKey(Vote,on_delete=models.CASCADE)

    class Meta:
        managed = False
        db_table = 'result'


