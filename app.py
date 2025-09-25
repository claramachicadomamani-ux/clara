from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'una_clave_secreta_muy_segura' 

usuarios_registrados = {}

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        nombre_usuario = request.form['username']
        contrasena = request.form['password']
        color_favorito = request.form['favorite_color']

        usuarios_registrados[nombre_usuario] = {
            'contrasena': contrasena,
            'color': color_favorito
        }
        
        return redirect(url_for('login'))
        
    return render_template('registro.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username == 'admin' and password == '12345678':
            session['username'] = username
            session['color'] = '#87CEEB' 
            return redirect(url_for('bienvenido'))
        
        elif username in usuarios_registrados and usuarios_registrados[username]['contrasena'] == password:
            session['username'] = username
            session['color'] = usuarios_registrados[username]['color']
            return redirect(url_for('bienvenido'))
        
        else:
            error = 'Credenciales inválidas. Inténtalo de nuevo.'
    
    return render_template('login.html', error=error)

@app.route('/')
def index():
    if 'username' in session:
        return redirect(url_for('bienvenido'))
    return redirect(url_for('login'))

@app.route('/inicio')
def bienvenido():
    if 'username' in session:
        username = session['username']
        color_fondo = session['color']
        return render_template('bienvenido.html', username=username, color_fondo=color_fondo)
    return redirect(url_for('login'))

@app.route('/logout')
def logout():
    session.pop('username', None)
    session.pop('color', None)
    return redirect(url_for('login'))

if __name__ == "__main__":
    app.run(debug=True)