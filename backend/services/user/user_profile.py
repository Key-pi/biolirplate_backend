from typing import Tuple

from django.contrib.auth import get_user_model
from django.contrib.contenttypes.models import ContentType
from django.db import transaction

from apps.user.models import UserProfile

User = get_user_model()


class UserService:
    def __init__(self, user: User):
        self.user = user

    @classmethod
    def create_user(cls, *, username: str, **valid_data) -> User:
        with transaction.atomic():
            user = User.objects.create_user(
                username=username,
                **valid_data
            )
            UserProfile.objects.create(user=user)
        return user

    def update_user_profile(self, **valid_data) -> UserProfile:
        for field_name, value in valid_data.items():
            if hasattr(self.user, field_name):
                setattr(self.user, field_name, value)
            if hasattr(self.user.profile, field_name):
                setattr(self.user.profile, field_name, value)

        with transaction.atomic():
            self.user.save()
            self.user.profile.save()

        return self.user.profile

