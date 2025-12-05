from django.contrib import admin
from .models import Review, ContactRequest
#review
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'rating', 'date', 'status')
    list_filter = ('rating', 'status', 'date')
    search_fields = ('name', 'email', 'comment')
    ordering = ('-id',)

#contact
@admin.register(ContactRequest)
class ContactRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'service','message', 'created_at')
    search_fields = ('name', 'email', 'phone')
    list_filter = ('service',)
