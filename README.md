# 📚 Sistema de Administración de Biblioteca

Este es un software de escritorio desarrollado en **Python** diseñado para la gestión integral de libros. El proyecto aplica conceptos avanzados de desarrollo como la arquitectura de capas y la integridad de datos.


## 🎓 Contexto del Proyecto
Este sistema fue desarrollado originalmente como parte de las actividades prácticas de mi **primer año de la Tecnicatura Superior en Desarrollo de Software**. 


## ✨ Características Principales
* **Gestión CRUD Completa:** Permite añadir, visualizar, actualizar y eliminar registros de libros de forma persistente.
* **Arquitectura MVC:** Separación clara entre la lógica de datos (`models.py`), la interfaz de usuario (`views.py`) y la gestión de eventos (`controllers.py`).
* **Base de Datos Relacional:** Implementación de **SQLite3** para un almacenamiento ligero y eficiente.
* **Validación de Datos (UX):** Los campos de ISBN, Año y Páginas cuentan con validación en tiempo real para permitir únicamente caracteres numéricos.

## 🛠️ Tecnologías Utilizadas
* **Lenguaje:** Python 3.x
* **GUI:** Tkinter / Custom Styles (TTK)
* **Base de Datos:** SQLite3
* **Patrón de Diseño:** Modelo-Vista-Controlador (MVC)

## 🚀 Cómo ejecutar el proyecto
1. Asegúrate de tener instalado Python en tu sistema.
2. Clona este repositorio o descarga los archivos.
3. Abre una terminal en la carpeta del proyecto.
4. Ejecuta el comando:
   ```bash
   python main.py

## Vista Previa
![Interfaz del Sistema](img/Interfaz.png)