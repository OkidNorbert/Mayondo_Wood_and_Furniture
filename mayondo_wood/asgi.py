"""
ASGI config for mayondo_wood project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mayondo_wood.settings')

application = get_asgi_application()
