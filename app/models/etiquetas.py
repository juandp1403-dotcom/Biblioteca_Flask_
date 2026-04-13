from flask_login import UserMixin
from app import db
from io import BytesIO
import base64
import os
from flask import url_for, current_app

class Etiqueta(db.Model):
    __tablename__ = 'etiquetas'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(55), nullable=False, unique =True)

    publicaciones = db.relationship('Publicacion', secondary='publicacion_etiqueta', back_populates='etiquetas')

    def __repr__(self):
        return f'<Etiqueta {self.nombre}>'