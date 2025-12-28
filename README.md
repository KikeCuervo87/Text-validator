# Validador de Archivo TXT – Django

Aplicación web desarrollada en Django que permite cargar un archivo plano `.txt`
separado por comas y validar su estructura y contenido según reglas definidas.

---

## Descripción del problema

El sistema permite subir un archivo `.txt` con 5 columnas separadas por comas
y valida cada fila según los siguientes criterios:

1. El archivo debe tener exactamente 5 columnas
2. Columna 1: número entero entre 3 y 10 caracteres
3. Columna 2: correo electrónico válido
4. Columna 3: solo valores `CC` o `TI`
5. Columna 4: valor numérico entre 500000 y 1500000
6. Columna 5: acepta cualquier valor

El resultado de la validación se muestra en pantalla indicando:
- Fila y columna del error, o
- Mensaje de archivo validado correctamente

---

## Tecnologías utilizadas

- Python 3
- Django 4
- HTML
- CSV (archivos planos separados por comas)

---

## Estructura del proyecto

```text
Text-validator/
├── manage.py
├── db.sqlite3
├── requirements.txt
├── README.md
├── text_validator/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── validator/
    ├── views.py
    ├── forms.py
    ├── urls.py
    └── templates/
        └── validator/
            └── upload.html
```
---

## Instalación y ejecución

Ubicarse en la carpeta del proyecto

- cd Text-validator

Crear el entorno virtual

- python3 -m venv envDjango

Activar el entorno virtual

- source envDjango/bin/activate

Instalar dependencias

- pip install -r requirements.txt

Ejecutar migraciones

- python manage.py migrate

Ejecutar el servidor

- python manage.py runserver

Abrir en el navegador:

http://127.0.0.1:8000/


## Formato del archivo .txt esperado

Ejemplo de archivo válido:

123456,john.doe@email.com,CC,800000,Texto libre
987654321,ana@test.com,TI,1200000,Cualquier valor

## Validaciones realizadas

- Se valida el número exacto de columnas por fila
- Las validaciones se realizan fila por fila
- Los errores indican número de fila y columna
- Si no existen errores, se muestra un mensaje de éxito

## Consideraciones técnicas

- El archivo es .txt, pero se procesa como CSV debido a que es un archivo plano separado por comas
- No se almacenan datos en base de datos
- El entorno virtual no se incluye en la entrega


## AUTOR
Esteban Cuervo