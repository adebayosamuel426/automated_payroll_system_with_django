from rest_framework import serializers
from .models import MyUser
from authemail.serializers import SignupSerializer
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
import re


class CustomSignupSerializer(SignupSerializer):
  password2 = serializers.CharField(write_only=True)

  def validate(self, data):
    password = data.get("password")
    password2 = data.get("password2")

    if password != password2:
      raise serializers.ValidationError({"password": "passwords do not match"})

        # 3. Custom strength rules 
    if len(password) < 8:
      raise serializers.ValidationError({"password": "password too short"})
    
    if not re.search(r"[A-Z]", password):
            raise serializers.ValidationError({"password": "Password must contain at least one uppercase letter."})

    if not re.search(r"[a-z]", password):
            raise serializers.ValidationError({"password": "Password must contain at least one lowercase letter."})

    if not re.search(r"[0-9]", password):
            raise serializers.ValidationError({"password": "Password must contain at least one number."})

    if not re.search(r"[^A-Za-z0-9]", password):
            raise serializers.ValidationError({"password": "Password must contain at least one special character."})
    

    try:
      validate_password(password)
    except ValidationError as e:
      raise serializers.ValidationError({"password" : list(e.messages)})
    
    return data




class UserSerializer(serializers.ModelSerializer):
  
  class Meta:
    model = MyUser
    fields = ['id', 'first_name', 'email','last_name', 'role', 'image' ]


class UpdateUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = MyUser
        fields = ['first_name', 'first_name','email','last_name', 'role', 'image' ]
        read_only_fields= ['email', 'role']

# class UpdateUserSerializer(serializers.ModelSerializer):

#   class Meta:
#     model = MyUser
#     fields = ['email','first_name','last_name', 'role' ]

#   def update(self, ,validated_data):
#    # Create and return a new `Snippet` instance, given the validated data.
#     return MyUser.objects.create_user(
#       email = validated_data["email"],
#       password = validated_data["password"],
#       first_name = validated_data["first_name"],
#       last_name = validated_data["last_name"],
#       role = validated_data["role"]
#     )
  
