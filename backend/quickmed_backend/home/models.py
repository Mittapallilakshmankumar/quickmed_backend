from django.db import models
#review
class Review(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    rating = models.IntegerField()
    comment = models.TextField(max_length=500)
    date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=20, default='approved')

    def __str__(self):
        return f"{self.name} ({self.rating})"

#contect
class ContactRequest(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    service = models.CharField(max_length=50)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.service}"
