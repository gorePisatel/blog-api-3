# Python modules
from decouple import config


SECRET_KEY = config('PROJECT_SECRET_KEY', default='any-default-secret-key', cast=str)
ENV_ID = config('PROJECT_ENV_ID', default='dev', cast=str)
ALLOWED_ENV_IDS = ('dev', 'prod')