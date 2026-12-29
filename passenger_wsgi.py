import os
import sys

# Add the project directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Set the Django settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "corelink_digital.settings")

# Import the WSGI application from the project's wsgi.py
from corelink_digital.wsgi import application
