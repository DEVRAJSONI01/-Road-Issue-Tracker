from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from functools import wraps

citizen_bp = Blueprint('citizen', __name__, url_prefix='/citizen')


def citizen_required(f):
    """Decorator to ensure user is a citizen"""
    @wraps(f)
    @login_required
    def decorated_function(*args, **kwargs):
        if not current_user.is_citizen():
            flash('Access denied. Citizens only.', 'danger')
            return redirect(url_for('admin.dashboard'))
        return f(*args, **kwargs)
    return decorated_function


@citizen_bp.route('/dashboard')
@citizen_required
def dashboard():
    """Citizen dashboard"""
    from app.models.complaint import Complaint
    
    # Get user's complaints
    complaints = Complaint.query.filter_by(user_id=current_user.id).order_by(
        Complaint.created_at.desc()
    ).all()
    
    # Calculate statistics
    total_complaints = len(complaints)
    pending = len([c for c in complaints if c.is_pending()])
    in_progress = len([c for c in complaints if c.is_in_progress()])
    resolved = len([c for c in complaints if c.is_resolved()])
    
    return render_template('citizen_dashboard.html',
                         complaints=complaints,
                         total=total_complaints,
                         pending=pending,
                         in_progress=in_progress,
                         resolved=resolved)


@citizen_bp.route('/complaint/new')
@citizen_required
def new_complaint():
    """Show form to create new complaint"""
    from app.models.complaint import Complaint
    return render_template('new_complaint.html', categories=Complaint.CATEGORIES)


@citizen_bp.route('/complaint/create', methods=['POST'])
@citizen_required
def create_complaint():
    """Handle complaint creation with file upload"""
    from app.services.complaint_service import ComplaintService
    from app.services.file_service import FileService
    
    # Get form data
    category = request.form.get('category')
    description = request.form.get('description')
    location = request.form.get('location')
    latitude = request.form.get('latitude')
    longitude = request.form.get('longitude')
    
    # Handle file upload
    image_path = None
    if 'image' in request.files:
        file = request.files['image']
        if file.filename:
            if not FileService.allowed_file(file.filename):
                flash('Invalid file type. Only images are allowed.', 'danger')
                return redirect(url_for('citizen.new_complaint'))
            
            image_path = FileService.save_uploaded_file(file)
            if not image_path:
                flash('Failed to upload image', 'warning')
    
    # Create complaint
    success, complaint, message = ComplaintService.create_complaint(
        user_id=current_user.id,
        category=category,
        description=description,
        location=location,
        latitude=float(latitude) if latitude else None,
        longitude=float(longitude) if longitude else None,
        image_path=image_path
    )
    
    if success:
        flash(message, 'success')
        return redirect(url_for('citizen.dashboard'))
    else:
        flash(message, 'danger')
        return redirect(url_for('citizen.new_complaint'))


@citizen_bp.route('/complaint/<int:complaint_id>')
@citizen_required
def view_complaint(complaint_id):
    """View complaint details"""
    from app.services.complaint_service import ComplaintService
    
    complaint = ComplaintService.get_complaint_by_id(complaint_id)
    
    if not complaint:
        flash('Complaint not found', 'danger')
        return redirect(url_for('citizen.dashboard'))
    
    # Ensure user owns this complaint
    if complaint.user_id != current_user.id:
        flash('Access denied', 'danger')
        return redirect(url_for('citizen.dashboard'))
    
    return render_template('view_complaint.html', complaint=complaint)


@citizen_bp.route('/complaint/<int:complaint_id>/delete', methods=['POST'])
@citizen_required
def delete_complaint(complaint_id):
    """Delete a complaint"""
    from app.services.complaint_service import ComplaintService
    from app.services.file_service import FileService
    
    complaint = ComplaintService.get_complaint_by_id(complaint_id)
    
    if not complaint:
        flash('Complaint not found', 'danger')
        return redirect(url_for('citizen.dashboard'))
    
    # Ensure user owns this complaint
    if complaint.user_id != current_user.id:
        flash('Access denied', 'danger')
        return redirect(url_for('citizen.dashboard'))
    
    # Delete associated image if exists
    if complaint.image_path:
        FileService.delete_file(complaint.image_path)
    
    success, message = ComplaintService.delete_complaint(complaint_id)
    
    if success:
        flash(message, 'success')
    else:
        flash(message, 'danger')
    
    return redirect(url_for('citizen.dashboard'))
