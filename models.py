# Import SQLAlchemy for database operations
from flask_sqlalchemy import SQLAlchemy

# Import UserMixin for user authentication
from flask_login import UserMixin

# Create database object
db = SQLAlchemy()


# User table
class User(UserMixin, db.Model):

    # Primary Key
    id = db.Column(db.Integer, primary_key=True)

    # Username field
    username = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    # Password field
    password = db.Column(
        db.String(200),
        nullable=False
    )