from app import db
from app.models.complaint import Complaint
from datetime import datetime


class ComplaintService:
    """Service class for complaint CRUD operations following OOP principles"""
    
    @staticmethod
    def create_complaint(user_id, category, description, location, 
                        latitude=None, longitude=None, image_path=None):
        """Create a new complaint"""
        try:
            complaint = Complaint(
                user_id=user_id,
                category=category,
                description=description,
                location=location,
                latitude=latitude,
                longitude=longitude,
                image_path=image_path
            )
            db.session.add(complaint)
            db.session.commit()
            return True, complaint, "Complaint submitted successfully"
        except Exception as e:
            db.session.rollback()
            return False, None, f"Failed to create complaint: {str(e)}"
    
    @staticmethod
    def get_complaint_by_id(complaint_id):
        """Get complaint by ID"""
        return Complaint.query.get(complaint_id)
    
    @staticmethod
    def get_user_complaints(user_id, status=None):
        """Get all complaints for a user, optionally filtered by status"""
        query = Complaint.query.filter_by(user_id=user_id)
        
        if status:
            query = query.filter_by(status=status)
        
        return query.order_by(Complaint.created_at.desc()).all()
    
    @staticmethod
    def get_all_complaints(category=None, status=None, location=None):
        """Get all complaints with optional filters"""
        query = Complaint.query
        
        if category:
            query = query.filter_by(category=category)
        
        if status:
            query = query.filter_by(status=status)
        
        if location:
            query = query.filter(Complaint.location.ilike(f'%{location}%'))
        
        return query.order_by(Complaint.created_at.desc()).all()
    
    @staticmethod
    def update_complaint_status(complaint_id, new_status, admin_id=None, admin_notes=None):
        """Update complaint status (admin action)"""
        try:
            complaint = Complaint.query.get(complaint_id)
            
            if not complaint:
                return False, "Complaint not found"
            
            complaint.update_status(new_status, admin_id, admin_notes)
            db.session.commit()
            
            return True, "Complaint status updated successfully"
        except ValueError as e:
            return False, str(e)
        except Exception as e:
            db.session.rollback()
            return False, f"Failed to update complaint: {str(e)}"
    
    @staticmethod
    def delete_complaint(complaint_id):
        """Delete a complaint"""
        try:
            complaint = Complaint.query.get(complaint_id)
            
            if not complaint:
                return False, "Complaint not found"
            
            db.session.delete(complaint)
            db.session.commit()
            
            return True, "Complaint deleted successfully"
        except Exception as e:
            db.session.rollback()
            return False, f"Failed to delete complaint: {str(e)}"
    
    @staticmethod
    def get_complaint_statistics():
        """Get overall complaint statistics"""
        total = Complaint.query.count()
        pending = Complaint.query.filter_by(status='Pending').count()
        in_progress = Complaint.query.filter_by(status='In Progress').count()
        resolved = Complaint.query.filter_by(status='Resolved').count()
        
        return {
            'total': total,
            'pending': pending,
            'in_progress': in_progress,
            'resolved': resolved
        }
    
    @staticmethod
    def get_category_statistics():
        """Get category-wise complaint count"""
        from sqlalchemy import func
        
        category_stats = db.session.query(
            Complaint.category,
            func.count(Complaint.id)
        ).group_by(Complaint.category).all()
        
        return {category: count for category, count in category_stats}
