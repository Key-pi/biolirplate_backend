# just for example

# from django.conf import settings
# from django.http import HttpResponse
# from django.views.generic import TemplateView
# from rest_framework import status
# from rest_framework.exceptions import ValidationError
# from rest_framework.generics import GenericAPIView
# from rest_framework.authentication import SessionAuthentication
#

# class TestOAuth2View(TemplateView):
#     template_name = 'test_oauth2.html'
#     extra_context = {
#         'SOCIAL_AUTH_GOOGLE_OAUTH2_KEY': settings.SOCIAL_AUTH_GOOGLE_OAUTH2_KEY,
#         'SOCIAL_AUTH_GOOGLE_OAUTH2_SECRET': settings.SOCIAL_AUTH_GOOGLE_OAUTH2_SECRET,
#         'PUBLIC_KEY': 'BNiyAS4wGbOcBdOamrzbaHTRf4boz7yTgsAAQIJB_WTStv5Wr7JqR7hqHrBaobp4VtR4pCPuqYMWme7oiXo41Ck'
#     }

#
# class AdminPushSubscriptionView(GenericAPIView):
#     authentication_classes = (SessionAuthentication, )
#     def post(self, request):  # noqa
#         from fcm_django.models import FCMDevice
#         data = request.data
#         if 'registration_id' not in data:
#             raise ValidationError('registration_id not found in request')
#         try:
#             fcm_device = FCMDevice.objects.get(registration_id=data['registration_id'])
#         except FCMDevice.DoesNotExist:
#             fcm_device = FCMDevice.objects.create(
#                 registration_id=data['registration_id'],
#                 user=request.user,
#                 active=True
#             )
#
#         return HttpResponse({}, status=status.HTTP_201_CREATED)
#
#
# def firebase_file(request) -> HttpResponse:
#     file_location = settings.BASE_DIR / 'admin/static/js/firebase-messaging-sw.js'
#     with open(file_location, 'r') as f:
#         file_data = f.read()
#     response = HttpResponse(file_data, content_type='application/x-javascript; charset=utf-8')
#     return response
