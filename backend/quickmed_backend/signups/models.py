from django.db import models

class Signup(models.Model):
    firstName = models.CharField(max_length=50)
    lastName = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, null=True, blank=True)
    password = models.CharField(max_length=200)   # hashed password
    google_user = models.BooleanField(default=False)
    registeredAt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email
