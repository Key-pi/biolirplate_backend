from django.contrib.admin import AdminSite
from django.contrib.admin.apps import AdminConfig
from django.http import HttpRequest
from django.urls import path
from django.utils import translation
from django.utils.translation import gettext_lazy as _


class ren45ameAdminSite(AdminSite):
    site_header = _('ren45ame')
    index_title = _("Control panel")
    site_url = ''

    def get_app_list(self, request: HttpRequest):
        """
        Return a sorted list of all the installed apps that have been
        registered in this site.
        """
        app_dict = self._build_app_dict(request)

        # Sort the apps alphabetically.
        app_list = app_dict.values()

        apps_names_order = 'user', 'auth', 'appeal', 'staff',  # noqa: E501

        app_list = []
        for app_name in apps_names_order:
            app = app_dict.get(app_name)
            if app:
                app_list.append(app)

        # Sort the models alphabetically within each app.
        # for app in app_list:
        #     app['models'].sort(key=lambda x: x['name'])

        return app_list

    # def each_context(self, request):
    #     context = super().each_context(request)
    #     if request.user.is_authenticated:
    #         translation.activate(request.user.profile.language)
    #     return context

class ren45ameAdminSiteAdminConfig(AdminConfig):
    default_site = 'admin.ren45ameAdminSite'


admin_site = ren45ameAdminSite()
