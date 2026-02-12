# Import route blueprints
from app.routes.auth import auth_bp
from app.routes.citizen import citizen_bp
from app.routes.admin import admin_bp

__all__ = ['auth_bp', 'citizen_bp', 'admin_bp']
