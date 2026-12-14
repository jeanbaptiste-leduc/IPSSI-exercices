from django.db import models


class User(models.Model):

    last_name = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10)
    address = models.CharField(max_length=255)
    zip_code = models.CharField(max_length=5)
    city = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    job_title = models.CharField(max_length=100)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
