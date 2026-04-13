from flask_login import UserMixin
from app import db
from io import BytesIO
import base64
import os
from flask import url_for, current_app

publicacion_etiqueta = db.Table('publicacion_etiqueta',
    db.Column('publicacion_id', db.Integer, db.ForeignKey('publicaciones.id'), primary_key=True),
    db.Column('etiqueta_id', db.Integer, db.ForeignKey('etiquetas.id'), primary_key=True)
)
class Publicacion(db.Model):
    __tablename__ = 'publicaciones'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(255), nullable=False)
    contenido = db.Column(db.Text, nullable=False)
    idusuario = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    usuario = db.relationship('User', back_populates='publicaciones')
    etiquetas = db.relationship('Etiqueta', secondary=publicacion_etiqueta, back_populates='publicaciones')

    def __repr__(self):
        return f'<Publicacion {self.titulo}>'