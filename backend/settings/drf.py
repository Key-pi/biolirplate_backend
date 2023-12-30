REST_FRAMEWORK: dict = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
        'rest_framework.authentication.TokenAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated'
    ],
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema'
}



# swagger docs
SPECTACULAR_SETTINGS: dict = {
    'TITLE': 'ren45ame api',
    'VERSION': '1.0.0',
    'COMPONENT_SPLIT_REQUEST': True,
    'DESCRIPTION': 'DESCRIPTION bla bla',
    # OTHER SETTINGS
}
