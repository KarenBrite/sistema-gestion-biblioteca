#models.py
import dbConn as dbConn

class librosModel():
    '''librosModel Modelo de la tabla libros.
    '''
    def __init__(self):
        '''__init__ Constructor de la clase, establece la conexión a la base
        de datos e intenta crear la tabla si no existe..
        '''
        self.titulo = ''
        self.autor = ''
        self.editorial = ''
        self.anio = 0
        self.paginas = 0
        self.isbn = 0

        #Abre la conexión con la base de datos Biblioteca y si no existe la crea.
        self.conn = dbConn.dbConn('biblioteca.sqlite3')
        #Crea la tabla libros si no existe.
        tableName = 'libros'
        fieldsDescripcion = '('\
            'id INTEGER PRIMARY KEY AUTOINCREMENT, '\
            'titulo TEXT NOT NULL UNIQUE, '\
            'autor TEXT NOT NULL, '\
            'editorial TEXT NOT NULL, '\
            'anio INTEGER NOT NULL, '\
            'paginas INTEGER NOT NULL, '\
            'isbn TEXT NOT NULL UNIQUE)'
        #Ejecuta el comando en la base de datos.
        self.conn.createTable(tableName=tableName, fieldsDescripcion=fieldsDescripcion)

    def create(self, titulo: str, autor: str, editorial: str, anio: str, paginas: str, isbn: str) -> list:
        '''create crea un nuevo registro en la base de datos.

        Args:
            titulo (str): título del libro.
            autor (str): autor del libro.
            editorial (str): editorial de publicación del libro.
            anio (str): año de publicación del libro.
            paginas (str): cantidad de páginas del libro.
            isbn (str): International Standard Book Number del libro.

        Returns:
            list: Devuelve el registro creado.
        '''
        command = 'INSERT INTO libros (titulo, autor, editorial, anio, paginas, isbn) VALUES (?, ?, ?, ?, ?, ?)'
        values = (titulo, autor, editorial, anio, paginas, isbn)
        return self.conn.execute(command, values)

    def read(self, id: int):
        '''read Lee un registro de la base de datos.

        Args:
            id (int): Id del registro a leer.

        Returns:
            list: Retorna el registro leído.
        '''
        command = 'SELECT * FROM libros WHERE id = ?'
        values = (id,)
        return self.conn.execute(command, values)

    def update(self, id: str, titulo: str, autor: str, editorial: str, anio: str, paginas: str, isbn: str) -> list:
        '''update Actualiza un registro en la base de datos

        Args:
            id (str): Ide del registro a modificar.
            titulo (str): Título del libro.
            autor (str): Autor del libro.
            editorial (str): Editorial del libro.
            anio (str): Año de publicación del libro.
            paginas (str): Páginas del libro.
            isbn (str): Interenational Standard Book Number del libro.

        Returns:
            list: Retorna el registro modificado.
        '''
        command = 'UPDATE libros SET titulo = ?, autor = ?, editorial = ?, anio = ?, paginas = ?, isbn = ? WHERE id = ?'
        values = (titulo, autor, editorial, anio, paginas, isbn, id)
        return self.conn.execute(command, values)

    def delete(self, id: str):
        '''delete Borra un registro de la base de datos.

        Args:
            id (str): Id del registro a borrar.

        Returns:
            list: Devuelve el registro borrado.
        '''
        command = 'DELETE FROM libros WHERE id = ?'
        values = (id,)
        return self.conn.execute(command, values)

    def getAllData(self):
        '''getAllData Recupera todos los registros de la base de datos.

        Returns:
            list: devuelve una lista de libros.
        '''
        command = 'SELECT * FROM libros'
        return self.conn.execute(command)

    def __del__(self):
        '''__del__ Destructor de la clase.'''
        del self.conn
