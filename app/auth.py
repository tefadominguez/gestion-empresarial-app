from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models import User
from app import db, login_manager
from flask_login import login_user, logout_user, login_required
from werkzeug.security import generate_password_hash, check_password_hash
import re

auth = Blueprint('auth', __name__)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


def validar_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)


# ================= LOGIN =================

@auth.route('/login', methods=['GET', 'POST'])
def login():
    error = None

    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()

        if not email or not password:
            error = "Completar todos los campos"
            return render_template('login.html', error=error)

        user = User.query.filter_by(email=email).first()

        if not user or not check_password_hash(user.password, password):
            error = "Credenciales incorrectas"
            return render_template('login.html', error=error)

        login_user(user)
        return redirect(url_for('main.dashboard'))

    return render_template('login.html', error=error)


# ================= REGISTER =================

@auth.route('/register', methods=['GET', 'POST'])
def register():
    error = None

    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()

        if not nombre or not email or not password:
            error = "Completar todos los campos"
            return render_template('register.html', error=error)

        if not validar_email(email):
            error = "Email inválido"
            return render_template('register.html', error=error)

        if User.query.filter_by(email=email).first():
            error = "El email ya está registrado"
            return render_template('register.html', error=error)

        nuevo = User(
            nombre=nombre,
            email=email,
            password=generate_password_hash(password),
            rol='admin'
        )

        db.session.add(nuevo)
        db.session.commit()

        flash("Usuario registrado correctamente")
        return redirect(url_for('auth.login'))

    return render_template('register.html', error=error)


# ================= LOGOUT =================

@auth.route('/logout')
@login_required
def logout():
    logout_user()
    flash("Sesión cerrada")
    return redirect(url_for('auth.login'))