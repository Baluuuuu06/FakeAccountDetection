import sys
import os

# Add the root directory to the python path so it can find app.py
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from app import app

# Vercel needs the WSGI application object to be named 'app'
# which we have imported above.
