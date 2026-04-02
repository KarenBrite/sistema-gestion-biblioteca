#views.py
import tkinter as tk
from tkinter import ttk, messagebox

class librosView():
    def __init__(self, root):
        '''Constructor de la clase'''
        self.root = root
        self.root.title('Administración de Biblioteca')
        
        # Función interna para validar que solo entren números
        def solo_numeros(char):
            return char.isdigit() or char == ""
        
        # Registramos la validación en el sistema de Tkinter
        self.validador = self.root.register(solo_numeros)

        self.frame1 = ttk.Frame(self.root, border=2, relief='groove')
        self.frame1.grid(padx=5, pady=5, row=0, column=0, sticky=tk.N+tk.S+tk.E+tk.W)

        #ID
        self.labelId = ttk.Label(self.frame1, text='Id: ')
        self.labelId.grid(row=0, column=0, padx=5, pady=5)

        self.textvarId = tk.StringVar()
        self.entryId = ttk.Entry(self.frame1, textvariable=self.textvarId, state='disabled')
        self.entryId.grid(row=0, column=1, padx=5, pady=5)

        #TITULO
        self.labelTitulo = ttk.Label(self.frame1, text='Título: ')
        self.labelTitulo.grid(row=1, column=0, padx=5, pady=5, sticky='e')

        self.textvarTitulo = tk.StringVar()
        self.entryTitulo = ttk.Entry(self.frame1, textvariable=self.textvarTitulo)
        self.entryTitulo.grid(row=1, column=1, padx=5, pady=5)

        #AUTOR
        self.labelAutor = ttk.Label(self.frame1, text='Autor: ')
        self.labelAutor.grid(row=0, column=2, padx=5, pady=5, sticky='e')

        self.textvarAutor = tk.StringVar()
        self.entryAutor = ttk.Entry(self.frame1, textvariable=self.textvarAutor)
        self.entryAutor.grid(row=0, column=3, padx=5, pady=5)

        #EDITORIAL
        self.labelEditorial = ttk.Label(self.frame1, text='Editorial: ')
        self.labelEditorial.grid(row=1, column=2, padx=5, pady=5, sticky=tk.E)

        self.textvarEditorial = tk.StringVar()
        self.entryEditorial = ttk.Entry(self.frame1, textvariable=self.textvarEditorial)
        self.entryEditorial.grid(row=1, column=3, padx=5, pady=5)

        #AÑO
        self.labelAnio = ttk.Label(self.frame1, text='Año: ')
        self.labelAnio.grid(row=0, column=4, padx=5, pady=5, sticky=tk.E)
        
        self.textvarAnio = tk.StringVar()
        self.entryAnio = ttk.Entry(self.frame1, textvariable=self.textvarAnio, 
                                   validate="key", validatecommand=(self.validador, '%S'))
        self.entryAnio.grid(row=0, column=5, padx=5, pady=5)

        #PÁGINAS
        self.labelPaginas = ttk.Label(self.frame1, text='Páginas: ')
        self.labelPaginas.grid(row=1, column=4, padx=5, pady=5, sticky=tk.E)

        self.textvarPaginas = tk.StringVar()
        self.entryPaginas = ttk.Entry(self.frame1, textvariable=self.textvarPaginas,
                                      validate="key", validatecommand=(self.validador, '%S'))
        self.entryPaginas.grid(row=1, column=5, padx=5, pady=5)

        #ISBN
        self.labelIsbn = ttk.Label(self.frame1, text='ISBN: ')
        self.labelIsbn.grid(row=0, column=6, padx=5, pady=5, sticky='e')

        self.textvarIsbn = tk.StringVar()
        self.entryIsbn = ttk.Entry(self.frame1, textvariable=self.textvarIsbn,
                                   validate="key", validatecommand=(self.validador, '%S'))
        self.entryIsbn.grid(row=0, column=7, padx=5, pady=5)

        self.frame2 = ttk.Frame(self.root, border=0)
        self.frame2.grid(padx=5, pady=5, row=1, column=0, sticky='nsew')

        #Aplicamos estilos y los modificamos para la cabecera del treeview.
        self.style = ttk.Style(self.root)
        self.style.theme_use('clam')
        self.style.configure("Treeview.Heading", background='grey', foreground='white')

        #Define el nombre y el ancho en píxeles de las columnas.
        columns = {'Id': 50, 'Título': 200, 'Autor': 200, 'Editorial': 110, 'Año': 50, 'Páginas': 50, 'ISBN': 80}
        self.treeview = ttk.Treeview(self.frame2, columns=tuple(columns.keys()), show='headings', height=14, selectmode='browse')
        #Define las cabeceras
        for clave, valor in columns.items():
            self.treeview.heading(clave, text=clave)
            self.treeview.column(clave, width=valor)

        self.treeview.grid(row=0, column=0, sticky='nsew')

        #Añade un barra lateral de scroll (enrollado).
        scrollbar = ttk.Scrollbar(self.frame2, orient=tk.VERTICAL, command=self.treeview.yview)
        #self.treeview.configure(yscroll=scrollbar.set)
        self.treeview.configure(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky='ns')

        self.frame3 = ttk.Frame(self.root, border=0)
        self.frame3.grid(padx=5, pady=5, row=2, column=0, sticky='nsesw')

        self.buttonAdd = ttk.Button(self.frame3, text='Añadir')
        self.buttonAdd.pack(side=tk.LEFT, padx=5, pady=5, fill=tk.X, expand=True)

        self.buttonUpdate = ttk.Button(self.frame3, text='Actualizar')
        self.buttonUpdate.pack(side=tk.LEFT, padx=5, pady=5, fill=tk.X, expand=True)

        self.buttonRemove = ttk.Button(self.frame3, text='Eliminar')
        self.buttonRemove.pack(side=tk.LEFT, padx=5, pady=5, fill=tk.X, expand=True)

        self.buttonClear = ttk.Button(self.frame3, text='Limpiar')
        self.buttonClear.pack(side=tk.LEFT, padx=5, pady=5, fill=tk.X, expand=True)

        self.frame4 = ttk.Frame(self.root, border=1, relief='groove')
        self.frame4.grid(padx=5, pady=5, row=3, column=0, columnspan=2, sticky=tk.N+tk.S+tk.E+tk.W)

        statusbar = tk.Label(self.frame4, text='Tabla Libros', bd=1, relief=tk.SUNKEN, anchor=tk.W)
        statusbar.pack(side=tk.BOTTOM, fill=tk.X)

    def getId(self):
        '''getId Obtiene el valor de textvarId

        Returns:
            str: retorna el valor de textvarId
        '''
        return self.textvarId.get()

    def setId(self, id: str):
        '''setId establece el valor de textvarId.

        Args:
            id (str): valor de textvarId.
        '''
        self.textvarId.set(id)

    def getTitulo(self):
        '''getTitulo obtiene el valor de Titulo.

        Returns:
            str: retorna el valor de titulo.
        '''
        return self.textvarTitulo.get()

    def setTitulo(self, titulo):
        '''setTitulo establece el valor de titulo.

        Args:
            titulo (_type_): _description_
        '''
        self.textvarTitulo.set(titulo)

    def getAutor(self):
        '''getAutor devuelve el valor de Autor.

        Returns:
            str: devuelve el valor de Autor.
        '''
        return self.textvarAutor.get()

    def setAutor(self, author: str):
        '''setAutor establece el valor de Autor.

        Args:
            author (str): nombre del autor.
        '''
        self.textvarAutor.set(author)

    def getEditorial(self):
        return self.textvarEditorial.get()

    def setEditorial(self, editorial):
        self.textvarEditorial.set(editorial)

    def getAnio(self):
        return self.textvarAnio.get()

    def setAnio(self, year):
        self.textvarAnio.set(year)

    def getPaginas(self):
        return self.textvarPaginas.get()

    def setPaginas(self, pages):
        self.textvarPaginas.set(pages)

    def getIsbn(self):
        return self.textvarIsbn.get()

    def setIsbn(self, isbn: str):
        '''setIsbn Establece el valor de ISBN.

        Args:
            isbn (str): ISBN del libro.
        '''
        self.textvarIsbn.set(isbn)

    def getCursorId(self) -> str:
        '''getCursorId obtiene el valor de Id del cursor.

        Returns:
            str: devuelve el valor de Id del cursor.
        '''
        selectedLbData = self.treeview.selection()[0]
        id = self.treeview.item(selectedLbData)['values'][0]
        return id

    def getCursorTitulo(self) -> str:
        '''getCursorTitulo obtiene el valor de Titulo del cursor.

        Returns:
            str: devuelve el valor de Titulo del cursor.
        '''
        selectedLbData = self.treeview.selection()[0]
        titulo = self.treeview.item(selectedLbData)['values'][1]
        return titulo

    def getCursorAutor(self) -> str:
        selectedLbData = self.treeview.selection()[0]
        author = self.treeview.item(selectedLbData)['values'][2]
        return author

    def getCursorEditorial(self):
        selectedLbData = self.treeview.selection()[0]
        editorial = self.treeview.item(selectedLbData)['values'][3]
        return editorial

    def getCursorAnio(self):
        selectedLbData = self.treeview.selection()[0]
        year = self.treeview.item(selectedLbData)['values'][4]
        return year

    def getCursorPaginas(self):
        selectedLbData = self.treeview.selection()[0]
        paginas = self.treeview.item(selectedLbData)['values'][5]
        return paginas

    def getCursorIsbn(self):
        selectedLbData = self.treeview.selection()[0]
        isbn = self.treeview.item(selectedLbData)['values'][6]
        return isbn

    def setTreeview(self, data: list):
        '''setTreeview pones datos en el treeview

        Args:
            data (list): recibe datos como lista.
        '''
        #Sale si no trae datos y evita la asignación de datos vacios.
        if not data: return

        #Elimina los datos anteriores.
        self.treeview.delete(*self.treeview.get_children())
        #Asigna los datos del data.
        for row in data:
            #Inserta una row en el treeview.
            self.treeview.insert('', tk.END, text=row[0], values=row)

    def showMessageBox(self, message: str, title: str, type: str):
        '''showMessageBox muestra un mensaje en una ventana emergente.

        Args:
            message (str): mensaje a mostrar.
            title (str): titulo de la ventana.
            type (str): tipo de ventana.
        '''
        if type == 'info':
            messagebox.showinfo(title, message)
        elif type == 'warning':
            messagebox.showwarning(title, message)
        elif type == 'error':
            messagebox.showerror(title, message)
