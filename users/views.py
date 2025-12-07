from .models import MyUser
from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response 
from .serializers import UserSerializer, CustomSignupSerializer, UpdateUserSerializer
from django.contrib.auth import authenticate
from authemail.views import Signup


class CustomSignupView(Signup):
  serializer_class= CustomSignupSerializer


class UserViewSet(viewsets.ModelViewSet):
  queryset = MyUser.objects.all()
  serializer_class = UserSerializer
  permission_classes = [permissions.IsAdminUser]


class UpdateUserViewSet(viewsets.GenericViewSet):
  queryset =MyUser.objects.all()
  serializer_class = UpdateUserSerializer
  permission_classes = [permissions.IsAuthenticated]

  @action(detail=False, methods=["get", "patch"], url_path='me')
  def me(self, request):
    user = request.user

    if request.method == "GET":
      serializer = self.get_serializer(user)
      return Response(serializer.data)
    
    if request.method == "patch":
      serializer = self.get_serializer(user, data=request.data, partial=True)
      serializer.is_valid(raise_exception=True)
      serializer.save()
      return Response(serializer.data)





  # @action(detail=False, methods=['post'], permission_classes=[permissions.AllowAny])
  # def register(self, request):
  #   serializer = RegistrationSerializer(data=request.data)
  #   if serializer.is_valid():
  #     user = serializer.save()
  #     return Response(UserSerializer(user).data,status=status.HTTP_201_CREATED)
  #   return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
  
  # @action(detail=False, methods=['post'], permission_classes=permissions.AllowAny)
  # def login(self, request):
  #   email = request.data.get("email")
  #   password = request.data.get("password")
  #   user = authenticate(email=email, password=password)
  #   if user:
  #     return Response(UserSerializer(user).data)
  #   return Response({"error": "invalid credential"}, status=status.HTTP_401_UNAUTHORIZED)