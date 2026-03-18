# Poblador de Ontología RDF desde Excel
### Autor: Manuel Cámara Serrano

## Descripción

Este proyecto implementa una aplicación en Python que permite poblar automáticamente una ontología RDF a partir de un archivo Excel utilizando la librería **RDFlib**.

La aplicación se encarga de:

* Carga una ontología base (`Futbol.rdf`)
* Lee datos desde un archivo Excel (`datos_futbol.xlsx`)
* Genera individuos con sus propiedades y relaciones
* Exporta el resultado en un nuevo archivo RDF (`futbol_final.rdf`)

---

## Requisitos

Antes de ejecutar el proyecto, debes de tener instalado:

* Python 3.8 o superior
* pip (gestor de paquetes de Python)

---

## Instalación del entorno

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu_usuario/tu_repositorio.git
cd tu_repositorio
```

---

### 2. Crear entorno virtual

```bash
python -m venv venv
```

---

### 3. Activar entorno virtual

#### En Windows (PowerShell):

```bash
venv\Scripts\activate
```

Si da error de permisos:

```bash
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
```

#### En Linux/Mac:

```bash
source venv/bin/activate
```

---

### 4. Instalar dependencias

```bash
pip install rdflib pandas openpyxl
```

---

##  Estructura del proyecto

```
ontologia_Futbol/
│
├── main.py
├── Futbol.rdf
├── datos_futbol.xlsx
├── README.md
└── venv/
```

---

## Ejecución

Para ejecutar la aplicación introduciremos en la terminal:

```bash
python main.py
```

---

##  Resultado

Tras la ejecución se generará el archivo:

```
futbol_final.rdf
```

Este archivo contiene:

* Individuos creados automáticamente
* Propiedades de datos (string, int, float, datetime)
* Relaciones entre individuos

---

## Visualización

Para visualizarlo abriremos el archivo generado con Protégé para verificar:

* Clases
* Individuos
* Object Properties
* Data Properties

---

##  Funcionamiento

El sistema:

1. Lee cada hoja del Excel como una clase
2. Cada fila representa un individuo
3. La columna `uri` define el identificador del individuo
4. Las demás columnas se transforman en propiedades RDF

---

## Librerías utilizadas

* rdflib
* pandas
* openpyxl

---
