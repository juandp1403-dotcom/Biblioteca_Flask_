from flask import Blueprint, render_template, request, redirect, url_for, jsonify, send_file
from flask_login import login_required, current_user
from app.models.users import User
from app.models.perfil import Perfil
from app import db
from io import BytesIO
import base64
import json

bp = Blueprint('perfil', __name__, url_prefix='/Perfil')

@bp.route('/<int:id>')
@login_required
def ver_perfil(id):
    user = User.query.get_or_404(id)
    perfil = user.perfil  # Accede al perfil relacionado
    return render_template('perfil/detail.html', user=user, perfil=perfil)

@bp.route('/all')
@login_required
def ver_perfiles():
    users = User.query.all()
    return render_template('perfil/index.html', users=users)

@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def editar_perfil(id):
    if current_user.id != id:
        return redirect(url_for('perfil.ver_perfil', id=current_user.id))

    user = User.query.get_or_404(id)
    perfil = user.perfil 
    if request.method == 'POST':
        descripcion = request.form['descripcion']
        if perfil:
            perfil.descripcion = descripcion  
        else:
            nuevo_perfil = Perfil(descripcion=descripcion, idusuario=user.id)  
            db.session.add(nuevo_perfil)
        db.session.commit()
        return redirect(url_for('perfil.ver_perfil', id=user.id))
    return render_template('perfil/edit.html', user=user, perfil=perfil)