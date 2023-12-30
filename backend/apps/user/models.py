import random
import string
import uuid
from datetime import timedelta

from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.template.loader import get_template
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from django_lifecycle import LifecycleModelMixin, hook, AFTER_CREATE  # noqa
from django_lifecycle import LifecycleModelMixin, hook, AFTER_CREATE  # noqa
from rest_framework.authtoken.models import Token
from django.core.validators import RegexValidator



class User(AbstractUser):
    email = models.EmailField(_('Email address'), blank=True, null=True)

    class Meta:
        verbose_name = _('User')
        verbose_name_plural = _('Users')

    @property
    def authorization_header_token(self) -> Token:
        token, created = Token.objects.get_or_create(user=self)
        return token

    def remove_tokens(self):
        Token.objects.filter(user=self).delete()

    def remove_user_info(self):
        self.email = ''
        self.first_name = ''
        self.save()


class UserProfile(models.Model):
    user = models.OneToOneField(to=User, on_delete=models.deletion.CASCADE, related_name='profile')
    language = models.CharField(_('Язык'), max_length=10, choices=settings.LANGUAGES, default=settings.LANGUAGE_CODE)
    birth_date = models.DateField(_('Дата рождения'), blank=True, null=True)
    deletion_date = models.DateTimeField(_('Дата удаления'), blank=True, null=True)

    class Meta:
        verbose_name = _('User profile'),
        verbose_name_plural = _('User profiles')

    def __str__(self):
        return f'{self.user.username}|{self.language}'


