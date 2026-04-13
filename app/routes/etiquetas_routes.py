from flask import Blueprint, render_template, request, redirect, url_for, jsonify, send_file
from flask_login import login_required
from app.models.users import User
from app.models.publicacion import Publicacion
from app.models.etiquetas import Etiqueta
from app import db
from io import BytesIO
import base64
import json

bp = Blueprint('etiqueta', __name__, url_prefix='/Etiqueta')

@bp.route('/')
@login_required
def index():
    etiquetas = Etiqueta.query.all()
    return render_template('etiquetas/index.html', etiquetas=etiquetas)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    if request.method == 'POST':
        nombre = request.form['nombre']
        nueva_etiqueta = Etiqueta(nombre=nombre)
        db.session.add(nueva_etiqueta)
        db.session.commit()        
        return redirect(url_for('etiqueta.index'))
    return render_template('etiquetas/add.html')

@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    etiqueta = Etiqueta.query.get_or_404(id)
    if request.method == 'POST':
        etiqueta.nombre = request.form['nombre']
        db.session.commit()        
        return redirect(url_for('etiqueta.index'))   
    return render_template('etiquetas/edit.html', etiqueta=etiqueta)

@bp.route('/delete/<int:id>')
@login_required
def delete(id):
    etiqueta = Etiqueta.query.get_or_404(id)    
    db.session.delete(etiqueta)
    db.session.commit()    
    return redirect(url_for('etiqueta.index'))
@bp.route('/<int:id>')
@login_required
def detail(id):
    etiqueta = Etiqueta.query.get_or_404(id)
    return render_template('etiquetas/detail.html', etiqueta=etiqueta)