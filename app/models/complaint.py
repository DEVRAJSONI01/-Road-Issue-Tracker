from datetime import datetime
from app import db


class Complaint(db.Model):
    """Complaint model for road issue reports using OOP principles"""
    
    __tablename__ = 'complaints'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True)
    
    # Foreign key
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    
    # Complaint details
    category = db.Column(db.String(50), nullable=False, index=True)  # Pothole, Garbage, Streetlight, etc.
    description = db.Column(db.Text, nullable=False)
    location = db.Column(db.String(255), nullable=False)
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    
    # Status tracking
    status = db.Column(db.String(20), nullable=False, default='Pending', index=True)  # Pending, In Progress, Resolved
    
    # File upload
    image_path = db.Column(db.String(255))
    
    # Admin notes
    admin_notes = db.Column(db.Text)
    resolved_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    
    # Timestamps
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, index=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    resolved_at = db.Column(db.DateTime)
    
    # Categories constant
    CATEGORIES = [
        'Pothole',
        'Garbage Dump',
        'Broken Streetlight',
        'Damaged Road',
        'Water Logging',
        'Damaged Footpath',
        'Other'
    ]
    
    # Status constant
    STATUSES = ['Pending', 'In Progress', 'Resolved']
    
    def __init__(self, user_id, category, description, location, 
                 latitude=None, longitude=None, image_path=None):
        """Initialize Complaint object"""
        self.user_id = user_id
        self.category = category
        self.description = description
        self.location = location
        self.latitude = latitude
        self.longitude = longitude
        self.image_path = image_path
        self.status = 'Pending'
    
    def update_status(self, new_status, admin_id=None, admin_notes=None):
        """Update complaint status with validation"""
        if new_status not in self.STATUSES:
            raise ValueError(f"Invalid status. Must be one of {self.STATUSES}")
        
        self.status = new_status
        if admin_notes:
            self.admin_notes = admin_notes
        
        if new_status == 'Resolved':
            self.resolved_at = datetime.utcnow()
            self.resolved_by = admin_id
        
        self.updated_at = datetime.utcnow()
    
    def get_days_pending(self):
        """Calculate days since complaint was filed"""
        if self.resolved_at:
            delta = self.resolved_at - self.created_at
        else:
            delta = datetime.utcnow() - self.created_at
        return delta.days
    
    def is_pending(self):
        """Check if complaint is pending"""
        return self.status == 'Pending'
    
    def is_in_progress(self):
        """Check if complaint is in progress"""
        return self.status == 'In Progress'
    
    def is_resolved(self):
        """Check if complaint is resolved"""
        return self.status == 'Resolved'
    
    def to_dict(self):
        """Convert complaint object to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'username': self.user.username if self.user else None,
            'category': self.category,
            'description': self.description,
            'location': self.location,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'status': self.status,
            'image_path': self.image_path,
            'admin_notes': self.admin_notes,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'resolved_at': self.resolved_at.isoformat() if self.resolved_at else None,
            'days_pending': self.get_days_pending()
        }
    
    def __repr__(self):
        """String representation of Complaint"""
        return f'<Complaint {self.id}: {self.category} - {self.status}>'
