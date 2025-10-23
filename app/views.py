# app/views.py

from flask import redirect, url_for, request
from flask_admin import AdminIndexView
from flask_admin.contrib.sqla import ModelView

from flask_login import current_user

# Import your models here to use them in the views
from .models import ExploreButtons
from .extensions import db


# --- 1. Secure the Main Admin Index Page ---
class SecureAdminIndexView(AdminIndexView):
    def is_accessible(self):
        # Deny access if not authenticated or not admin
        if not current_user.is_authenticated:
            return False
        return current_user.is_admin

    def inaccessible_callback(self, name, **kwargs):
        # Redirect to the login page if not authorized
        return redirect(url_for('auth.login', next=request.url))

# --- 2. Base Secure Model View ---
class SecureModelView(ModelView):
    def is_accessible(self):
        if not current_user.is_authenticated:
            return False
        return current_user.is_admin

    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for('auth.login', next=request.url))

# --- 3. Custom View for Page Model ---
class PageView(SecureModelView):
    # The 'content' column is a TEXT field, which should use a textarea widget. 
    # Flask-Admin usually handles this, but we can configure the form columns explicitly.
    form_columns = ['slug', 'title', 'description'] 

# --- 4. Custom View for User Model---
class UserView(SecureModelView):
    # CRITICAL FIX: Explicitly define fields to entirely bypass auto-generation 
    # of the problematic 'password' field, which is causing the AttributeError.
    form_columns = ['username', 'is_admin']
    
    # You may also want to list the columns shown on the index page:
    column_list = ['username', 'is_admin']

# --- 5. Custom View for ExploreSubsectionButtons Model (UPDATED) ---
class ExploreView(SecureModelView):
    column_list = ['category', 'title', 'url_for_link', 'buttons']
    
    # Remove 'button_data' from form_columns
    form_columns = ['category', 'title', 'url_for_link', 'buttons'] 

    # --- CRITICAL FIX: Use Inline Models to edit the related buttons ---
    inline_models = [
        # Tells Flask-Admin to show a form for the ExploreButton model
        (ExploreButtons, dict(form_columns=['id', 'name', 'content', 'image_url']))
    ]