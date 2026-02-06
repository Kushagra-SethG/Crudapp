import sys
import os

# Make sure parent directory (project root) is on sys.path so we can import app
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app import db, app

with app.app_context():
    db.create_all()
    print('db.create_all() completed')
