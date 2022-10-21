import os

#!FLASK
from flask import Flask, render_template
from flask import redirect, request, url_for
from flask import send_from_directory, session

#!DATABASE
from peliculas import PeliculasDB

app = Flask(__name__);
app.secret_key = 'secret_key'

# ! RUTA INICIAL
@app.route("/")
def index():
    PDB = PeliculasDB();
    peliculas = PDB.consulta();
    return render_template('index.html', _peliculas=peliculas)

# ! RUTA DE LOGEO
@app.route("/login")
def loginForm():
    if 'username' in session:
        return redirect(url_for('admin'))
    return render_template("auth/login.html")

@app.route("/login/", methods=['POST'])
def login():
    
    if request.method == 'POST':

        _nombre = request.form["nombreForm"]
        _clave = request.form["claveForm"]
        
        if _nombre == 'admin' and _clave == '1234':
            _username = session['username'] = _nombre
            print(_username)
            return redirect(url_for("admin"))
    
    return redirect(url_for("loginForm"))

@app.route("/logout/")
def logout():
    if 'username' in session:
        session.pop('username')
        return redirect(url_for('index'))

# ! RUTA DE IMAGENES
@app.route("/images/<img>")
def images(img):
    return send_from_directory(os.path.join('templates/images/'), img)

# ! RUTAS ADMINISTRATIVAS SOLO CON PERMISOS
@app.route("/admin")
def admin():
    if 'username' in session:
        print("LOGEADO CON ")
        print(session["username"])
        PDB = PeliculasDB();
        peliculas = PDB.consulta();
        return render_template('admin/admin.html', _peliculas=peliculas)
    else:
        return redirect(url_for('loginForm'))

# ! RUTAS DE GUARDADO DE DATOS Y BORRADO
@app.route("/admin/guardar", methods = ['GET', 'POST'])
def admin_guardar():
    if "username" in session:
        _nombre = request.form["nombreForm"]
        _sinopsis = request.form["sinopsisForm"]
        _img = request.files["imgForm"]
        _img.save(f"templates/images/"+f"{_nombre}.jpg")

        PDB = PeliculasDB();
        PDB.agregar(img=_nombre+'.jpg', nombre=_nombre, sinopsis=_sinopsis);

        return redirect(url_for('admin'))

    return redirect(url_for("login"))
    

@app.route("/admin/borrar/<id>", methods = ['POST'])
def admin_borrar(id):
    if 'username' in session:
        PDB = PeliculasDB();
        PDB.borrar(id=id);
        return redirect(url_for('admin'))
    return redirect(url_for("login"))
    

if __name__ == "__main__":
    app.run(debug=True);