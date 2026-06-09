from django.db import models

class Certificate(models.Model):

    student_name = models.CharField(max_length=100)

    course_name = models.CharField(max_length=100)

    completion_date = models.DateField()

    certificate_id = models.CharField(max_length=50)

    def __str__(self):
        return self.student_name
