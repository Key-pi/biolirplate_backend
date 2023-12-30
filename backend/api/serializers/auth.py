from django.contrib.auth import authenticate, get_user_model
from rest_framework import serializers


User = get_user_model()  # noqa


class BaseLoginSerializer(serializers.Serializer):  # noqa
    authorization_header_token = serializers.CharField(read_only=True)
    password_field = 'password'
    username_field = 'username'

    def validate(self, attrs) -> User:
        kwargs = {
            self.username_field: attrs[self.username_field],
            self.password_field: attrs[self.password_field]
        }

        user = authenticate(**kwargs)

        if not user:
            raise serializers.ValidationError('Incorrect username or password.')
        if not user.is_active:
            raise serializers.ValidationError('User is disabled.')

        return user


class LoginSerializer(BaseLoginSerializer):  # noqa
    phone_number = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True)

    password_field = 'password'
    username_field = 'phone_number'


class BaseUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('username',)
        read_only_fields = ('username',)
