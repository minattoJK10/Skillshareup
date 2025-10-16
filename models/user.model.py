"""
User Model using MongoEngine
MongoDB document schema for User collection (MVP schema)
"""

from mongoengine import Document, StringField, BooleanField, DateTimeField
from datetime import datetime
import bcrypt


class Users(Document):
    """Users document schema for MongoDB using MongoEngine"""

    # Schema fields (based on cahier de charge)
    email = StringField(required=True, unique=True)
    password_hash = StringField(required=True)
    name = StringField(required=True, max_length=100)
    role = StringField(required=True, choices=["student", "admin"], default="student")
    school = StringField(required=True, max_length=100)
    student_id = StringField(required=True, unique=True)
    is_verified = BooleanField(default=False)
    created_at = DateTimeField(default=datetime.utcnow)
    last_login = DateTimeField(default=None)

    # Meta options
    meta = {
        'collection': 'users',
        'indexes': [
            'email',
            'role',
            'school',
            'student_id'
        ]
    }

    # Password management
    def set_password(self, password: str):
        """Hash and set the user's password."""
        self.password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    def check_password(self, password: str) -> bool:
        """Check if the provided password matches the stored hash."""
        return bcrypt.checkpw(password.encode('utf-8'), self.password_hash.encode('utf-8'))
