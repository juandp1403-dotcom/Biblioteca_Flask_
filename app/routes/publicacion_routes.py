from flask import Blueprint, render_template, request, redirect, url_for, jsonify, send_file
from flask_login import current_user, login_required
from app.models.users import User
from app.models.publicacion import Publicacion
from app.models.etiquetas import Etiqueta
from app import db
from io import BytesIO
import base64
import json

bp = Blueprint('publicacion', __name__, url_prefix='/Publicacion')

@bp.route('/')
@login_required
def index():
    publicaciones = Publicacion.query.all()
    return render_template('publicaciones/index.html', publicaciones=publicaciones)

@bp.route('/detail/<int:id>')
@login_required
def detail(id):
    publicacion = Publicacion.query.get_or_404(id)
    return render_template('publicaciones/detail.html', publicacion=publicacion)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    etiquetas = Etiqueta.query.all()
    if request.method == 'POST':
        titulo = request.form['titulo']
        contenido = request.form['contenido']
        idusuario = current_user.id 
        etiquetas_ids = request.form.getlist('etiquetas')
        if not etiquetas_ids:
            return "Error: Debes seleccionar al menos una etiqueta.", 400
        nueva_publicacion = Publicacion(titulo=titulo, contenido=contenido, idusuario=current_user.id)
        for eid in etiquetas_ids:
            etiqueta = Etiqueta.query.get(int(eid))
            nueva_publicacion.etiquetas.append(etiqueta)
            
        db.session.add(nueva_publicacion)
        db.session.commit()        
        return redirect(url_for('publicacion.index'))
    users = User.query.all()
    return render_template('publicaciones/add.html', users=users, etiquetas=etiquetas)

@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    publicacion = Publicacion.query.get_or_404(id)
    etiquetas = Etiqueta.query.all()
    if request.method == 'POST':
        publicacion.titulo = request.form['titulo']
        publicacion.contenido = request.form['contenido']
        # No actualizamos el autor al editar, se conserva el propietario original.
        selected_etiquetas = request.form.getlist('etiquetas')
        publicacion.etiquetas.clear() 
        for eid in selected_etiquetas:
            etiqueta = Etiqueta.query.get(int(eid))
            if etiqueta:
                publicacion.etiquetas.append(etiqueta)
        db.session.commit()        
        return redirect(url_for('publicacion.index'))
    return render_template('publicaciones/edit.html', publicacion=publicacion, etiquetas=etiquetas)
        
@bp.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete(id):
    publicacion = Publicacion.query.get_or_404(id)
    db.session.delete(publicacion)
    db.session.commit()
    return redirect(url_for('publicacion.index'))
