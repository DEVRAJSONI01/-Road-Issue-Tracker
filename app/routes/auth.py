from flask import Blueprint, render_template, redirect, url_for, flash, request, session
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models.user import User

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')


class AuthService:
    """Service class for authentication operations following OOP principles"""
    
    @staticmethod
    def register_user(username, email, password, phone=None, address=None, role='citizen'):
        """Register a new user"""
        # Validate inputs
        if not username or not email or not password:
            return False, "All fields are required"
        
        # Check if user already exists
        if User.query.filter_by(username=username).first():
            return False, "Username already exists"
        
        if User.query.filter_by(email=email).first():
            return False, "Email already registered"
        
        # Create new user
        try:
            user = User(username=username, email=email, role=role, phone=phone, address=address)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            return True, "Registration successful"
        except Exception as e:
            db.session.rollback()
            return False, f"Registration failed: {str(e)}"
    
    @staticmethod
    def authenticate_user(email, password):
        """Authenticate user with email and password"""
        user = User.query.filter_by(email=email).first()
        
        if user and user.check_password(password):
            return True, user
        
        return False, None
    
    @staticmethod
    def login_user_session(user, remember=False):
        """Login user and create session"""
        login_user(user, remember=remember)
        return True


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Login route for both citizens and admins"""
    if current_user.is_authenticated:
        if current_user.is_admin():
            return redirect(url_for('admin.dashboard'))
        return redirect(url_for('citizen.dashboard'))
    
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        remember = request.form.get('remember', False)
        
        success, user = AuthService.authenticate_user(email, password)
        
        if success:
            AuthService.login_user_session(user, remember)
            flash(f'Welcome back, {user.username}!', 'success')
            
            # Redirect based on role
            next_page = request.args.get('next')
            if next_page:
                return redirect(next_page)
            elif user.is_admin():
                return redirect(url_for('admin.dashboard'))
            else:
                return redirect(url_for('citizen.dashboard'))
        else:
            flash('Invalid email or password', 'danger')
    
    return render_template('login.html')


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """Registration route for citizens"""
    if current_user.is_authenticated:
        return redirect(url_for('citizen.dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        phone = request.form.get('phone')
        address = request.form.get('address')
        
        # Validate password confirmation
        if password != confirm_password:
            flash('Passwords do not match', 'danger')
            return render_template('register.html')
        
        success, message = AuthService.register_user(
            username=username,
            email=email,
            password=password,
            phone=phone,
            address=address,
            role='citizen'
        )
        
        if success:
            flash(message + ' Please login.', 'success')
            return redirect(url_for('auth.login'))
        else:
            flash(message, 'danger')
    
    return render_template('register.html')


@auth_bp.route('/logout')
@login_required
def logout():
    """Logout current user"""
    logout_user()
    flash('You have been logged out successfully', 'info')
    return redirect(url_for('auth.login'))


@auth_bp.route('/')
def index():
    """Home page - redirect to login"""
    return redirect(url_for('auth.login'))
