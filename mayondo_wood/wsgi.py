"""
WSGI config for mayondo_wood project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mayondo_wood.settings')

application = get_wsgi_application()
