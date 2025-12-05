from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Review, ContactRequest
from .serializers import ReviewSerializer,ContactRequestSerializer
#review
class ReviewAPI(APIView):

    def get(self, request):
        reviews = Review.objects.all().order_by('-id')
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


#contact

class ContactAPI(APIView):
    def post(self, request):
        serializer = ContactRequestSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"success": True, "message": "We will contact you in 30 minutes"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
