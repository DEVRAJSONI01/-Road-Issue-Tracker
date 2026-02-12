from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from functools import wraps
from app import db
from app.models.complaint import Complaint
from sqlalchemy import func

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')


def admin_required(f):
    """Decorator to ensure user is an admin"""
    @wraps(f)
    @login_required
    def decorated_function(*args, **kwargs):
        if not current_user.is_admin():
            flash('Access denied. Admins only.', 'danger')
            return redirect(url_for('citizen.dashboard'))
        return f(*args, **kwargs)
    return decorated_function


@admin_bp.route('/dashboard')
@admin_required
def dashboard():
    """Admin dashboard with analytics"""
    # Get filter parameters
    category_filter = request.args.get('category', '')
    status_filter = request.args.get('status', '')
    location_filter = request.args.get('location', '')
    
    # Base query
    query = Complaint.query
    
    # Apply filters
    if category_filter:
        query = query.filter_by(category=category_filter)
    if status_filter:
        query = query.filter_by(status=status_filter)
    if location_filter:
        query = query.filter(Complaint.location.ilike(f'%{location_filter}%'))
    
    # Get filtered complaints
    complaints = query.order_by(Complaint.created_at.desc()).all()
    
    # Calculate analytics
    total_complaints = Complaint.query.count()
    pending_count = Complaint.query.filter_by(status='Pending').count()
    in_progress_count = Complaint.query.filter_by(status='In Progress').count()
    resolved_count = Complaint.query.filter_by(status='Resolved').count()
    
    # Category-wise count
    category_stats = db.session.query(
        Complaint.category, 
        func.count(Complaint.id)
    ).group_by(Complaint.category).all()
    
    category_data = {cat: count for cat, count in category_stats}
    
    return render_template('admin_dashboard.html',
                         complaints=complaints,
                         total_complaints=total_complaints,
                         pending=pending_count,
                         in_progress=in_progress_count,
                         resolved=resolved_count,
                         category_data=category_data,
                         categories=Complaint.CATEGORIES,
                         statuses=Complaint.STATUSES,
                         current_category=category_filter,
                         current_status=status_filter,
                         current_location=location_filter)


@admin_bp.route('/complaint/<int:complaint_id>')
@admin_required
def view_complaint(complaint_id):
    """View complaint details"""
    from app.services.complaint_service import ComplaintService
    
    complaint = ComplaintService.get_complaint_by_id(complaint_id)
    
    if not complaint:
        flash('Complaint not found', 'danger')
        return redirect(url_for('admin.dashboard'))
    
    return render_template('admin_view_complaint.html', 
                         complaint=complaint,
                         statuses=Complaint.STATUSES)


@admin_bp.route('/complaint/<int:complaint_id>/update-status', methods=['POST'])
@admin_required
def update_complaint_status(complaint_id):
    """Update complaint status"""
    from app.services.complaint_service import ComplaintService
    
    new_status = request.form.get('status')
    admin_notes = request.form.get('admin_notes')
    
    success, message = ComplaintService.update_complaint_status(
        complaint_id=complaint_id,
        new_status=new_status,
        admin_id=current_user.id,
        admin_notes=admin_notes
    )
    
    if success:
        flash(message, 'success')
    else:
        flash(message, 'danger')
    
    return redirect(url_for('admin.view_complaint', complaint_id=complaint_id))


@admin_bp.route('/analytics')
@admin_required
def analytics():
    """View detailed analytics"""
    from app.services.complaint_service import ComplaintService
    
    stats = ComplaintService.get_complaint_statistics()
    category_stats = ComplaintService.get_category_statistics()
    
    return render_template('analytics.html',
                         stats=stats,
                         category_stats=category_stats)
