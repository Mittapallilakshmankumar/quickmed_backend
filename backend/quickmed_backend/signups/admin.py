
from django.contrib import admin
from .models import Signup

class SignupAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "firstName",
        "lastName",
        "email",
        "phone",
        "google_user",
        "registeredAt",
    )
    search_fields = (
        "firstName",
        "lastName",
        "email",
        "phone",
    )
    list_filter = ("google_user", "registeredAt")

admin.site.register(Signup, SignupAdmin)
