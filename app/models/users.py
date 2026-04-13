from flask_login import UserMixin
from app import db
from io import BytesIO
import base64
import os
from flask import url_for, current_app
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(128), nullable=False)

    perfil = db.relationship('Perfil', back_populates='usuario', uselist=False)
    publicaciones = db.relationship('Publicacion', back_populates='usuario')
    def __repr__(self):
        return f'<User {self.username}>'
