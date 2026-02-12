from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from config import Config

# Initialize extensions
db = SQLAlchemy()
login_manager = LoginManager()
bcrypt = Bcrypt()

def create_app(config_class=Config):
    """Application factory pattern following OOP principles"""
    import os
    # Fix static folder path - it's in project root, not app folder
    static_folder = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static')
    template_folder = os.path.join(os.path.dirname(__file__), 'templates')
    
    app = Flask(__name__, static_folder=static_folder, template_folder=template_folder)
    app.config.from_object(config_class)
    
    # Initialize extensions with app
    db.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)
    
    # Configure login manager
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'info'
    
    # Initialize app-specific configurations
    config_class.init_app(app)
    
    # Register blueprints
    from app.routes.auth import auth_bp
    from app.routes.citizen import citizen_bp
    from app.routes.admin import admin_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(citizen_bp)
    app.register_blueprint(admin_bp)
    
    # Root route
    @app.route('/')
    def index():
        """Redirect to login page"""
        from flask import redirect, url_for
        return redirect(url_for('auth.login'))
    
    # Create database tables
    with app.app_context():
        db.create_all()
        # Create default admin user
        from app.models.user import User
        admin = User.query.filter_by(email='admin@roadissues.com').first()
        if not admin:
            admin = User(
                username='admin',
                email='admin@roadissues.com',
                role='admin'
            )
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
    
    return app
