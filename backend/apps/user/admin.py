import datetime

from django.contrib import admin, messages

from .models import User, UserProfile


class ProfileInlineAdmin(admin.StackedInline):
    model = UserProfile
    can_delete = False
    exclude = ('evaluate_app',)


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    queryset = User.objects.select_related('profile',)
    inlines = (
        ProfileInlineAdmin,
    )
    list_display = ('username',)
    fields = ('username', 'first_name',
              'last_name', 'is_active', 'date_joined', 'groups', 'is_staff')

    readonly_fields = ('date_joined',)

