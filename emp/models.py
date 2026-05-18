from django.db import models

# Create your models here.
class Employees(models.Model):
    empid=models.IntegerField()
    empname=models.CharField()
    deptname=models.CharField()
    salary=models.IntegerField()
    designation=models.CharField()
    image=models.ImageField(upload_to='emp1',null=True,blank=True)

    def __str__(self):
        return self.movie_name
