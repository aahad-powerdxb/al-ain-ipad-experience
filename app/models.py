from .extensions import db
from flask_login import UserMixin

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f'<User {self.username}>'

class Page(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(80), unique=True, nullable=False)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)

    def __repr__(self):
        return f'<Page {self.slug}>'

class Explore(db.Model):
    __tablename__ = 'explore'
    id = db.Column(db.Integer, primary_key=True)
    category = db.Column(db.String(80), unique=True, nullable=False)

    title = db.Column(db.String(80), unique=True, nullable=False)
    url_for_link = db.Column(db.String(200), nullable=False)

    buttons = db.relationship('ExploreButtons',
                              backref='subsection',
                              lazy='dynamic',
                              cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Explore {self.title}>'
    
class ExploreButtons(db.Model):
    __tablename__ = 'explore_button'
    id = db.Column(db.Integer, primary_key=True)
    
    # Button data fields
    name = db.Column(db.String(50), nullable=False)
    content = db.Column(db.String(255), nullable=False)
    image_url = db.Column(db.String(255))

    # Foreign Key linking back to the parent subsection
    subsection_id = db.Column(
        db.Integer,
        db.ForeignKey('explore.id', name='fk_explore_id'),
        nullable=False
    )
    
    def __repr__(self):
        return f'<Button {self.name} for Subsection {self.subsection_id}>'