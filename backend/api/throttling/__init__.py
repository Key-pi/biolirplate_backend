

from rest_framework.throttling import UserRateThrottle


class SendVerificationEmailUserRateThrottle(UserRateThrottle):
    burst = '5/min'
