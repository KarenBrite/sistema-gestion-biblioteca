#controllers.py
import views as views
import models as models

class librosController():
    '''librosController se encarga de manejar la vista y el modelo.
    '''
    def __init__(self, root: object) -> None:
        '''__init__ Constructor de la clase.

        Args:
            root (object): Ventana de la aplicación.
        '''
        self.root = root
        # Instanciamos el modelo.
        self.model = models.librosModel()
        # Instanciamos la vista.
        self.view = views.librosView(root)
        # Añade la función addToTreeview al botón de agregar.
        self.view.buttonAdd["command"] = self.addToTreeview
        # Añade la función removeFromTreeview al botón de eliminar.
        self.view.buttonUpdate["command"] = self.updateFromTreeview
        # Añade la función updateFromTreeview al botón de actualizar.
        self.view.buttonRemove["command"] = self.removeFromTreeview
        # Añade la función loadTreeviewToEntry al evento de selección de fila.
        self.view.buttonClear["command"] = self.clearForm

        # Añade la función loadTreeviewToEntry al evento de selección de fila.
        self.view.treeview.bind('<<TreeviewSelect>>', self.loadTreeviewToEntry)
        # Carga los datos de la base de datos al treeview.
        self.loadToTreeview()

    def loadToTreeview(self):
        '''loadToTreeview Carga los datos de la base de datos al treeview.
        '''
        data = self.model.getAllData()
        self.view.setTreeview(data)

    def addToTreeview(self):
        '''addToTreeview Agrega un registro a la base de datos y al treeview.'''
        #Solo si hay un registro seleccionado el el treeview.
        if self.view.textvarAutor.get() != '' and \
            self.view.textvarTitulo.get() != '' and \
            self.view.textvarEditorial.get() != '' and \
            self.view.textvarAnio.get() != '' and \
            self.view.textvarPaginas.get() != '' and \
            self.view.textvarIsbn.get() != '':

            self.addToDB()
            self.loadToTreeview()
            self.clearForm()
        else:
            self.view.showMessageBox(message='Debe llenar todos los campos.', title='Error', type='error')

    def removeFromTreeview(self):
        '''removeFromTreeview Elimina un registro de la base de datos y del treeview.'''
        #Solo si hay un registro seleccionado el el treeview.
        if self.view.treeview.selection():
            self.removeFromDB()
            self.loadToTreeview()
            self.clearForm()

    def updateFromTreeview(self):
        '''updateFromTreeview Actualiza un registro de la base de datos y del treeview.'''
        #Solo si hay un registro seleccionado el el treeview.
        if self.view.treeview.selection():
            self.updateDB()
            self.loadToTreeview()
            self.clearForm()

    def loadTreeviewToEntry(self, event=None):
        '''loadTreeviewToEntry Carga los datos del treeview a los Entry.'''
        #Solo si hay un registro seleccionado el el treeview.
        if self.view.treeview.selection():
            id = self.view.getCursorId()
            titulo = self.view.getCursorTitulo()
            autor = self.view.getCursorAutor()
            editorial = self.view.getCursorEditorial()
            anios = self.view.getCursorAnio()
            paginas = self.view.getCursorPaginas()
            isbn = self.view.getCursorIsbn()

            self.view.setId(id)
            self.view.setTitulo(titulo)
            self.view.setAutor(autor)
            self.view.setEditorial(editorial)
            self.view.setAnio(anios)
            self.view.setPaginas(paginas)
            self.view.setIsbn(isbn)

    def addToDB(self):
        '''addToDB Agrega un registro a la base de datos.'''
        titulo = self.view.getTitulo()
        autor = self.view.getAutor()
        editorial = self.view.getEditorial()
        anios = self.view.getAnio()
        paginas = self.view.getPaginas()
        isbn = self.view.getIsbn()
        self.model.create(titulo, autor, editorial, anios, paginas, isbn)

    def updateDB(self):
        '''updateDB Actualiza un registro de la base de datos.'''
        id = self.view.getCursorId()
        titulo = self.view.getTitulo()
        autor = self.view.getAutor()
        editorial = self.view.getEditorial()
        anios = self.view.getAnio()
        paginas = self.view.getPaginas()
        isbn = self.view.getIsbn()
        self.model.update(id, titulo, autor, editorial, anios, paginas, isbn)

    def removeFromDB(self):
        '''removeFromDB Elimina un registro de la base de datos.'''
        id = self.view.getCursorId()
        self.model.delete(id)

    def clearForm(self):
        '''clearForm Limpia los Entry del formulario.'''
        self.view.setId('')
        self.view.setTitulo('')
        self.view.setAutor('')
        self.view.setEditorial('')
        self.view.setAnio('')
        self.view.setPaginas('')
        self.view.setIsbn('')

        #Deselecciona fila de treeview.
        self.view.treeview.selection_remove(self.view.treeview.selection())

        return
