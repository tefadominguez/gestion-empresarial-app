from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models import Employee, Client
from app import db
from flask_login import login_required
import re

main = Blueprint('main', __name__)


def solo_letras(texto):
    return texto.replace(" ", "").isalpha()


def validar_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)


def solo_numeros(texto):
    return texto.isdigit()


@main.route('/')
@login_required
def dashboard():
    return render_template('dashboard.html')


# ================= EMPLEADOS =================

@main.route('/empleados')
@login_required
def empleados():
    empleados = Employee.query.all()
    return render_template('empleados.html', empleados=empleados)


@main.route('/empleados/crear', methods=['GET', 'POST'])
@login_required
def crear_empleado():
    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        email = request.form.get('email', '').strip()
        puesto = request.form.get('puesto', '').strip()

        if not nombre or not email or not puesto:
            flash("Todos los campos son obligatorios")
            return render_template('crear_empleado.html')

        if not solo_letras(nombre):
            flash("El nombre solo debe contener letras")
            return render_template('crear_empleado.html')

        if not solo_letras(puesto):
            flash("El puesto solo debe contener letras")
            return render_template('crear_empleado.html')

        if not validar_email(email):
            flash("Email inválido")
            return render_template('crear_empleado.html')

        existente = Employee.query.filter(
            db.func.lower(Employee.nombre) == nombre.lower()
        ).first()

        if existente:
            flash("Empleado ya existe")
            return render_template('crear_empleado.html')

        empleado = Employee(nombre=nombre, email=email, puesto=puesto)

        db.session.add(empleado)
        db.session.commit()

        flash("Empleado creado correctamente")
        return redirect(url_for('main.empleados'))

    return render_template('crear_empleado.html')


@main.route('/empleados/eliminar/<int:id>')
@login_required
def eliminar_empleado(id):
    empleado = Employee.query.get(id)

    if not empleado:
        flash("Empleado no encontrado")
        return redirect(url_for('main.empleados'))

    db.session.delete(empleado)
    db.session.commit()

    flash("Empleado eliminado correctamente")
    return redirect(url_for('main.empleados'))


# ================= CLIENTES =================

@main.route('/clientes')
@login_required
def clientes():
    clientes = Client.query.all()
    return render_template('clientes.html', clientes=clientes)


@main.route('/clientes/crear', methods=['GET', 'POST'])
@login_required
def crear_cliente():
    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        email = request.form.get('email', '').strip()
        telefono = request.form.get('telefono', '').strip()

        if not nombre or not email or not telefono:
            flash("Todos los campos son obligatorios")
            return render_template('crear_cliente.html')

        if not solo_letras(nombre):
            flash("El nombre solo debe contener letras")
            return render_template('crear_cliente.html')

        if not validar_email(email):
            flash("Email inválido")
            return render_template('crear_cliente.html')

        if not solo_numeros(telefono):
            flash("El teléfono solo debe contener números")
            return render_template('crear_cliente.html')

        cliente = Client(nombre=nombre, email=email, telefono=telefono)

        db.session.add(cliente)
        db.session.commit()

        flash("Cliente creado correctamente")
        return redirect(url_for('main.clientes'))

    return render_template('crear_cliente.html')


@main.route('/clientes/eliminar/<int:id>')
@login_required
def eliminar_cliente(id):
    cliente = Client.query.get(id)

    if not cliente:
        flash("Cliente no encontrado")
        return redirect(url_for('main.clientes'))

    db.session.delete(cliente)
    db.session.commit()

    flash("Cliente eliminado correctamente")
    return redirect(url_for('main.clientes'))