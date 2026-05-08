from .auth import auth_bp
from .expenses import expenses_bp
from .dashboard import dashboard_bp
from .analytics import analytics_bp
from .profile import profile_bp

__all__ = ['auth_bp', 'expenses_bp', 'dashboard_bp', 'analytics_bp', 'profile_bp']
