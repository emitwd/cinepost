import os
from flask import Flask, render_template, redirect, request, url_for, send_from_directory, session, flash
from flaskext.mysql import MySQL

app = Flask(__name__);
mysql = MySQL()
app.secret_key = 'secret_key'
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = ''
app.config['MYSQL_DATABASE_DB'] = 'flask'
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
mysql.init_app(app)

# ! RUTA INICIAL
@app.route("/")
def index():
    con = mysql.connect()
    cursor = con.cursor()

    table="""CREATE TABLE IF NOT EXISTS `flask`.`peliculas` 
    (`id` INT NOT NULL AUTO_INCREMENT , 
    `img` VARCHAR(244) NOT NULL , 
    `nombre` VARCHAR(244) NOT NULL , 
    `sinopsis` VARCHAR(244) NOT NULL , PRIMARY KEY (`id`)) ENGINE = InnoDB;"""

    cursor.execute(table)
    con.commit()

    query="""SELECT * FROM peliculas"""
    cursor = con.cursor()
    cursor.execute(query)
    peliculas = cursor.fetchall()
    con.close()
    return render_template('index.html', _peliculas=peliculas)

# ! RUTA DE LOGEO
@app.route("/login")
def loginForm():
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
        con = mysql.connect()
        cursor = con.cursor()
        query="""SELECT * FROM peliculas"""
        cursor = con.cursor()
        cursor.execute(query)
        peliculas = cursor.fetchall()
        con.close()
        return render_template('admin/admin.html', _peliculas=peliculas)
    else:
        return redirect(url_for('loginForm'))
    
    


#RUTAS DE GUARDADO DE DATOS Y BORRADO
@app.route("/admin/guardar", methods=["POST"])
def admin_guardar():
    if "username" in session:
        
        con = mysql.connect()
        cursor = con.cursor()

        _nombre = request.form["nombreForm"]
        _sinopsis = request.form["sinopsisForm"]
        _img = request.files["imgForm"]

        _img.save("templates/images/"+_nombre+'.jpg')

        insert=f"""INSERT INTO peliculas (img, nombre, sinopsis)
        VALUES('{_nombre+".jpg"}','{_nombre}','{_sinopsis}')"""

        cursor.execute(insert)
        con.commit()

        return redirect(url_for('admin'))
    

@app.route("/admin/borrar/<id>", methods=["POST"])
def admin_borrar(id):
    if 'username' in session:
        con = mysql.connect()
        cursor = con.cursor()
        insert=f"""DELETE FROM peliculas WHERE id='{id}'"""
        cursor.execute(insert)
        con.commit()
        return redirect(url_for('admin'))
    

if __name__ == "__main__":
    app.run(debug=True);