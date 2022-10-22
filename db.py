import psycopg2

try:
    class Database():
        #!CONECTAR Y CERRAR BASE DE DATOS
        def conectar(self):
            self.conDatabase = psycopg2.connect(
                host=f'ec2-35-170-146-54.compute-1.amazonaws.com',
                user=f'faaseayxedaagj',
                password=f'77fbc8994942b1d8f017c4dce6f01416acb6e70a210097820cd2acaf1cab37ab',
                database=f'd96ooancvk21s5',
                port=f'5432'
            )

            return self.conDatabase

        def cerrar(self):
            self.conDatabase.close()

        #!CREACION DE TABLAS
        def tabla(self):
            table="""CREATE TABLE IF NOT EXISTS peliculas (id serial not null primary key,
                    img VARCHAR(244) not null , 
                    nombre VARCHAR(244) not null , 
                    sinopsis VARCHAR(544) not null);"""
            try:
                con = self.conDatabase
                cur = con.cursor()
                cur.execute(table)
                con.commit()
            except:
                print("Error db.py | 17")

except Exception as ex:
    print(ex)