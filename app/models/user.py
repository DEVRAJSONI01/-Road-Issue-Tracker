from datetime import datetime
from flask_login import UserMixin
from app import db, bcrypt, login_manager


@login_manager.user_loader
def load_user(user_id):
    """Load user by ID for Flask-Login"""
    return User.query.get(int(user_id))


class User(db.Model, UserMixin):
    """User model for both Citizens and Admins using OOP principles"""
    
    __tablename__ = 'users'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True)
    
    # User credentials
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(128), nullable=False)
    
    # User information
    role = db.Column(db.String(20), nullable=False, default='citizen')  # 'citizen' or 'admin'
    phone = db.Column(db.String(15))
    address = db.Column(db.Text)
    
    # Timestamps
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    complaints = db.relationship('Complaint', foreign_keys='Complaint.user_id', 
                                backref='user', lazy='dynamic', cascade='all, delete-orphan')
    
    def __init__(self, username, email, role='citizen', phone=None, address=None):
        """Initialize User object"""
        self.username = username
        self.email = email
        self.role = role
        self.phone = phone
        self.address = address
    
    def set_password(self, password):
        """Hash and set user password"""
        self.password_hash = bcrypt.generate_password_hash(password).decode('utf-8')
    
    def check_password(self, password):
        """Verify password against hash"""
        return bcrypt.check_password_hash(self.password_hash, password)
    
    def is_admin(self):
        """Check if user is an admin"""
        return self.role == 'admin'
    
    def is_citizen(self):
        """Check if user is a citizen"""
        return self.role == 'citizen'
    
    def get_complaint_count(self):
        """Get total number of complaints filed by user"""
        return self.complaints.count()
    
    def get_complaints_by_status(self, status):
        """Get complaints filtered by status"""
        return self.complaints.filter_by(status=status).all()
    
    def to_dict(self):
        """Convert user object to dictionary"""
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'role': self.role,
            'phone': self.phone,
            'address': self.address,
            'created_at': self.created_at.isoformat(),
            'complaint_count': self.get_complaint_count()
        }
    
    def __repr__(self):
        """String representation of User"""
        return f'<User {self.username} ({self.role})>'
