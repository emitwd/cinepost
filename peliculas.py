from db import Database

class PeliculasDB():
    #!AGREGAR Y BORRAR PELICULAS
    def agregar(self, nombre, sinopsis, img):
        agregar=f"INSERT INTO peliculas (img, nombre, sinopsis) VALUES('{img}', '{nombre}', '{sinopsis}');"

        database = Database();
        con = database.conectar();
        cur = con.cursor();
        cur.execute(agregar);
        con.commit();

    def borrar(self, id):
        borrar=f"DELETE FROM peliculas WHERE id='{id}'"

        database = Database();
        con = database.conectar();
        cur = con.cursor();
        cur.execute(borrar);
        con.commit();

    def consulta(self):
        consulta = "SELECT * FROM peliculas"

        database = Database();
        con = database.conectar();
        cur = con.cursor();
        cur.execute(consulta);
        return cur.fetchall()

d = PeliculasDB();
d.agregar(nombre='dada', sinopsis='dada', img='adad')