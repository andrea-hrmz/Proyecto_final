
# Importar

from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
app.secret_key = 'granito-de-arena-clave-secreta'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///donaciones.db'
db = SQLAlchemy(app)

class Donacion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    numero = db.Column(db.String(19), nullable=False)
    expiracion = db.Column(db.String(5), nullable=False)
    monto = db.Column(db.Numeric(10, 2), nullable=False)

with app.app_context():
    db.create_all()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/donar')
def donar():
    return render_template('donar.html')


@app.route('/donacion', methods=['POST'])
def donacion():
    cantidad = request.form.get('cantidad')

    if not cantidad:
        return redirect('/donar')

    session['cantidad'] = cantidad

    return render_template('donacion.html')


# Procesamiento del formulario
@app.route('/form_donacion', methods=['POST'])
def form_donacion():
    nombre = request.form['nombre']
    numero = request.form['numero']
    expiracion = request.form['expiracion']

    monto = session.pop('cantidad', None)

    if not monto:
        return redirect('/donar')

    donacion = Donacion(
        nombre=nombre,
        numero=numero,
        expiracion=expiracion,
        monto=monto
    )

    db.session.add(donacion)
    db.session.commit()
    print("REGISTROS GUARDADOS:", Donacion.query.count())

    return redirect('/')

@app.route('/como-ayudar')
def como_ayudar():
    return render_template('como_ayudar.html')


app.run(debug=True)