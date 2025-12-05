from rest_framework import serializers
from .models import Review,ContactRequest
#review
class ReviewSerializer(serializers.ModelSerializer):
    avatar = serializers.SerializerMethodField()

    class Meta:
        model = Review
        fields = '__all__'

    def get_avatar(self, obj):
        if obj.name:
            return ''.join([i[0] for i in obj.name.split()]).upper()
        return "NA"

#contact
class ContactRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactRequest
        fields = '__all__'
