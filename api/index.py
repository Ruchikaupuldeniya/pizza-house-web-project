import sys
import os

# Add the parent directory (root folder) to the Python path.
# This ensures index.py can import app.py from the parent directory.
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app
