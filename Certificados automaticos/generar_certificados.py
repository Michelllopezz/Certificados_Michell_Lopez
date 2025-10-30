import pandas as pd
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
import os
import re

# Rutas
ruta_excel = "datos/datos (2).xlsx"
ruta_plantilla = "plantilla/Blue Minimalist Certificate Of Achievement (3).png"
carpeta_salida = "certificados"

os.makedirs(carpeta_salida, exist_ok=True)

# Leer Excel
df = pd.read_excel(ruta_excel)

def sanitizar_nombre(s):
    s = str(s).strip()
    s = re.sub(r'[\\/:"*?<>|]+', "", s)
    s = s.replace(" ", "_")
    return s

def generar_certificado(nombre, codigo, proyecto, espacio):
    nombre_file = sanitizar_nombre(nombre)
    ruta_salida = os.path.join(carpeta_salida, f"Certificado_{nombre_file}.pdf")

    c = canvas.Canvas(ruta_salida, pagesize=A4)
    width, height = A4

    # Fondo
    plantilla = ImageReader(ruta_plantilla)
    c.drawImage(plantilla, 0, 0, width=width, height=height)

    # Texto
    c.setFont("Helvetica-Bold", 26)
    c.drawCentredString(width/2, 420, str(nombre))

    c.setFont("Helvetica", 12)
    c.drawCentredString(width/2, 385, f"Código: {codigo}")
    c.drawCentredString(width/2, 360, f"Proyecto: {proyecto}")
    c.drawCentredString(width/2, 335, f"Espacio académico: {espacio}")

    c.save()
    print(f"✅ Certificado generado: {ruta_salida}")

# Recorrer filas del Excel
for _, fila in df.iterrows():
    generar_certificado(
        nombre=fila["Nombre completo del estudiante 1"],
        codigo=fila["Código del estudiante 1"],
        proyecto=fila["Nombre del Proyecto"],
        espacio=fila["Selecciona el espacio académico"]
    )

print("\n🎉 Todos los certificados fueron generados correctamente.")

