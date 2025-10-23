# app/__init__.py (Updated)

from flask import Flask, redirect, url_for, request
from .extensions import db, login_manager, migrate

from flask_admin import Admin
from .models import Page, User, Explore # Import models for table registration
from .views import SecureAdminIndexView, PageView, UserView, ExploreView

from flask_login import current_user


def create_app(config_name=None):
    from config import DevelopmentConfig, ProductionConfig
    app = Flask(__name__, instance_relative_config=False)

    if config_name is None:
        config_name = __import__('os').environ.get('FLASK_CONFIG', 'development')

    if config_name == 'production':
        app.config.from_object(ProductionConfig)
    else:
        app.config.from_object(DevelopmentConfig)

    # initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login' 

    migrate.init_app(app, db)

    # Import the auth file to register the user loader
    from . import admin_auth

    # Initialize Flask-Admin
    admin = Admin(app,
                  name='Admin Panel',
                  template_mode='bootstrap3',
                  index_view=SecureAdminIndexView()) # Use Secure Index View

    # Add model views to Flask-Admin (using the custom views)
    admin.add_view(PageView(Page, db.session))
    admin.add_view(UserView(User, db.session))
    admin.add_view(ExploreView(Explore, db.session))

    # register blueprints
    from .main import main as main_bp
    app.register_blueprint(main_bp)

    from .api import api as api_bp
    app.register_blueprint(api_bp, url_prefix='/api')

    from .auth import auth as auth_bp
    app.register_blueprint(auth_bp)
    
    return app