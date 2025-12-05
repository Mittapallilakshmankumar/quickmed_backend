
 

from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth.hashers import check_password  
from rest_framework import status
from .models import Signup
from .serializers import SignupSerializer


class SignupAPI(APIView):
    def post(self, request):
        serializer = SignupSerializer(data=request.data)
        
        if serializer.is_valid():
            # email exists check
            email = request.data.get("email")
            if Signup.objects.filter(email=email).exists():
                return Response(
                    {"status": False, "message": "User already exists"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            serializer.save()
            return Response(
                {"status": True, "message": "Signup Successful"},
                status=status.HTTP_201_CREATED
            )
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginAPI(APIView):
    def post(self, request):
        email = request.data.get("email", "").strip()
        password = request.data.get("password", "").strip()

        print("REQ DATA:", request.data)

        if not email or not password:
            print("ERROR: Empty input")
            return Response({"status": False, "message": "Email and password required"}, status=400)

        if not Signup.objects.filter(email=email).exists():
            print("ERROR: Email not found")
            return Response({"status": False, "message": "Account not found"}, status=400)

        user = Signup.objects.get(email=email)

        print("DB PASSWORD:", repr(user.password))
        print("Sent PASSWORD:", repr(password))

        # Check hashed password
        if not check_password(password, user.password):
            print("ERROR: Password mismatch (HASH CHECK)")
            return Response(
                {"status": False, "message": "Incorrect password"},
                status=400,
            )

        print("SUCCESS LOGIN")

        return Response(
            {
                "status": True,
                "message": "Login successful",
                "user": {"email": user.email}
            },
            status=200,
        )
