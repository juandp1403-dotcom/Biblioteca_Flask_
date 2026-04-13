from flask_login import UserMixin
from app import db
from io import BytesIO
import base64
import os
from flask import url_for, current_app

class Perfil(db.Model):
    __tablename__ = 'perfiles'
    id = db.Column(db.Integer, primary_key=True)
    descripcion = db.Column(db.String(255), nullable=True)
    idusuario = db.Column(db.Integer, db.ForeignKey('users.id'),unique= True, nullable=False)

    usuario = db.relationship('User', back_populates='perfil')

    def __repr__(self):
        return f'<Perfil {self.descripcion}>'