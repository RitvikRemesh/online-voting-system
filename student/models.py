from django.db import models

# Create your models here.
class Student(models.Model):
    student_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=45)
    dob = models.CharField(max_length=45)
    phone_no = models.CharField(max_length=11)
    gender = models.CharField(max_length=45)
    departmentl = models.CharField(max_length=45)
    class_field = models.CharField(db_column='class', max_length=45)  # Field renamed because it was a Python reserved word.
    year = models.CharField(max_length=45)
    status = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'student'


