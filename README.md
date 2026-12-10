# Phantom.Script v.1.0

<img width="1792" height="592" alt="Phantom.Script" src="https://github.com/user-attachments/assets/86f8b312-413b-4ae7-9a32-266ec0b8ed7b" />

---
**Phantom** es una herramienta hecha en Python para codificar y decodificar imagenes a **Base64**.

La idea de este programa es ayudar con experimentos de ciberseguridad que necesiten transferir imágenes codificadas por distintos medios como un .txt desencriptable y liviano.

> 🚧 **Estado:** Aún en desarrollo

---
Vista previa:

<img width="787" height="705" alt="image" src="https://github.com/user-attachments/assets/c29eb01f-fb97-441e-9d16-319e2a79dc29" />


## ⚡ Características

- 🔤 **ASCII**: codifica y decodifica imágenes de cualquier formato.
- 📄 **TXT**: Devuelve la codificación como un archivo .txt con nombre personalizado.

## 🏗️ Estructura del proyecto

```
phantom-script/
├── README.md
├── pyproject.toml
├── .gitignore
├── src/
│   └── phantom/
│       ├── __init__.py
│       ├── __main__.py      # permite ejecutar: python -m phantom
│       ├── app.py           # bucle principal
│       ├── core/
│       │   ├── __init__.py
│       │   └── converter.py # lógica de conversión
│       └── ui/
│           ├── __init__.py
│           ├── colors.py    # constantes de color
│           ├── screens.py   # banner, menú, ayuda
│           ├── handlers.py  # las funciones opcion_...
│           └── help/
│               ├── es.txt
│               └── en.txt
└── tests/
    └── test_converter.py
```

## 🚀 Arrancando:

### 1. Clone the repository

```bash
git clone https://github.com/MMLabsDev/Phantom.Script
```

### 2. Enter the project

```bash
cd Phantom.Script
```

### 3. Enter the main file
```bash
cd Phantom_Script
```

### 4. Install it in editable mode

```bash
pip install -e .
```

### 5. And for run Phantom...

```bash
phantom
```

Y eso es todo

Bienvenido a Phantom.Script

Ahora lo puedes usar solo escribiendo `phantom` desde terminal

### _(*Nota*: Las imagenes se guardan en la carpeta C:\Users\Usuario)_

## 📚​ Por qué lo hice? 

- Me interesa aprender a codificar y decodificar datos, así como entender su mecanismo.

- Quiero contribuir a la comodidad de los trabajos de ciberseguridad qué llevan tareas repetitivas creando un programa que abarque todas mis herramientas creadas.

- Para que principiantes de esta área puedan inspeccionar mi código y ver lo que se puede construir con programación. 
