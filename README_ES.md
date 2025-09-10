# Actividad Semana 7 - Código ASCII

Este proyecto fue desarrollado como parte de la **Asignatura de Arquitectura de Computadores** en la **Universidad de Cundinamarca**.

El programa implementa un sistema de **encriptación simple basada en ASCII** con entorno gráfico usando **Python y Flet**.

---

## 📖 Descripción general
El objetivo del proyecto es permitir al usuario ingresar un mensaje desde una interfaz gráfica, encriptarlo sumando **+1 al código ASCII** de cada carácter, y guardar el resultado en un archivo de texto llamado **`arqcomp.txt`**.  
Además, el programa muestra en pantalla los códigos ASCII de cada carácter, diferenciando entre **caracteres imprimibles** y **caracteres de control**.

---

## 🚀 Funcionalidades principales
- Ingreso de texto a través de un campo en la interfaz gráfica.
- Visualización del mensaje original.
- Encriptación automática (ASCII + 1) con visualización del mensaje encriptado.
- Visualización de una tabla con:
  - Carácter original.
  - Código ASCII en decimal.
  - Descripción (si es de control).
- Guardado automático del mensaje encriptado en `arqcomp.txt`.
- Reconoce correctamente:
  - Mayúsculas y minúsculas.
  - Números.
  - Símbolos.
  - Espacios y caracteres especiales.

---

## 📂 Estructura del proyecto
```
Proyecto_Semana7/
│-- main.py          # Código fuente en Python
│-- main.exe         # Ejecutable (generado con Flet Pack o PyInstaller)
│-- arqcomp.txt      # Archivo de salida con el mensaje encriptado
│-- README_ES.md     # Documentación en español
│-- README_EN.md     # Documentation in English
```

---

## 🛠 Requisitos previos
- Python 3.8 o superior.
- Librerías necesarias:
  - [Flet](https://flet.dev/) → `pip install flet`
  - PyInstaller (opcional, para generar el ejecutable) → `pip install pyinstaller`

---

## ⚙️ Instalación y ejecución

### 1. Clonar o descargar el proyecto
```bash
git clone https://github.com/bitsbyseb/ascii-app.git
cd ascii-app
```

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```
(Si no existe `requirements.txt`, instala manualmente: `pip install flet`).

### 3. Ejecutar en modo desarrollo
```bash
python main.py
```

### 4. Generar ejecutable (opcional)
Con PyInstaller:
```bash
pyinstaller --onefile --noconsole main.py
```
Con Flet Pack:
```bash
flet pack main.py
```

El ejecutable quedará en la carpeta `dist/`.

---

## 📋 Instrucciones de uso
1. Ejecutar el programa (`main.exe` o `python main.py`).
2. Escribir un mensaje en el campo de texto.
3. Pulsar el botón **Encriptar y Guardar**.
4. Ver el mensaje encriptado en pantalla y en el archivo `arqcomp.txt`.

---

## 👤 Autor
- **Nombre:** Johan Puentes  
- **Documento:** [tu documento aquí]  

