# -*- coding: utf-8 -*-
"""
Genera el CV limpio (una página, ATS) en texto plano y en .docx.
El .docx se convierte a PDF con exportar_pdf.ps1.

Estructura:
  curriculums/
    Sebastian_Beltran_CV_Sanatorio_Modelo.pdf   <- entregable
    estructura/  <- fuentes y generadores
    img/         <- foto y documentos
"""
import os

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
IMG = os.path.join(ROOT, "img")
FOTO = os.path.join(IMG, "foto cv.jpeg")

NOMBRE = "Sebastian_Beltran_CV_Sanatorio_Modelo"

CV = """SEBASTIAN BELTRAN
Técnico en Programación | Soporte IT y Mantenimiento de Sistemas
Celular: 11 5049-8432  |  sebastianbeltranbedoya@gmail.com  |  Berazategui, Buenos Aires
LinkedIn: linkedin.com/in/sebastian-beltran-44b551401  |  Portfolio: sebasbel2007.github.io/Portfolio

## PERFIL
Técnico en Programación egresado abanderado con el mejor promedio, con 200 horas de prácticas profesionalizantes certificadas. Perfil mixto: soporte y mantenimiento de PCs (Windows, software, hardware y resolución de fallas) y desarrollo de sistemas de gestión con PHP, MySQL, Python y JavaScript. Disponibilidad para integrarse al área de informática del sanatorio.

## FORMACIÓN
Técnico en Programación — Escuela de Educación Secundaria Técnica N° 5, Berazategui — 2026
Egresado abanderado con el mejor promedio.
Certificado de Prácticas Profesionalizantes — 200 horas: análisis, diseño, desarrollo y mantenimiento de sistemas informáticos; interpretación de requerimientos, escritura y verificación de código, detección y corrección de errores, documentación y adaptación de software.

## EXPERIENCIA
Freelancer — Diseño de piezas publicitarias (2025)
- Diseño de flyers para redes sociales y trato directo con clientes.
Dulce Porción — Atención al cliente y producción (2025)
- Toma de pedidos, control de insumos, ventas y entregas.
Maxikiosko TOMMY — Atención al cliente (2024)
- Manejo de caja, reposición y control de stock en turnos rotativos.

## HABILIDADES
- Soporte y mantenimiento: mantenimiento preventivo y correctivo de PCs, instalación y configuración de Windows, instalación de software, diagnóstico de fallas de hardware y software, respaldo de información y atención a usuarios.
- Desarrollo: PHP, MySQL, Python, JavaScript, Node.js, HTML5, CSS3, APIs REST, Git, GitHub, Firebase y Supabase.
- Datos y hardware: consultas SQL, integridad de datos, Arduino Mega y sensores.

## PROYECTOS
15 proyectos en producción, 14 con repositorio público: S.A.D (sistema de oficinas), Plataforma de Cursos, Proyecto Natación SMI, Sistema Jefa Preceptora y Rotiseria QR.
Demostraciones en vivo: https://sebasbel2007.github.io/Portfolio/

## PALABRAS CLAVE
Soporte IT, mantenimiento de PCs, Windows, resolución de fallas, hardware y software, PHP, MySQL, Python, JavaScript, Git, APIs REST, atención al cliente, trabajo en equipo.
"""

PANORAMA = """SEBASTIAN BELTRAN - PANORAMA DE COMPETENCIAS TECNICAS
Fuente de verdad para armar los CVs

1. IDENTIDAD
Nombre: Sebastian Beltran (Beltran Bedoya, Sebastian)
DNI: 96.409.477
Celular: 11 5049-8432 | WhatsApp: +54 9 11 3643-3699
Correo: sebastianbeltranbedoya@gmail.com
LinkedIn: linkedin.com/in/sebastian-beltran-44b551401
GitHub: github.com/sebasbel2007 | Portfolio: sebasbel2007.github.io/Portfolio
Ubicación: Marítimo, Berazategui - Buenos Aires, Argentina

2. FORMACION
Título: Técnico en Programación
Escuela: Escuela de Educación Secundaria Técnica N° 5, Berazategui (Provincia de Buenos Aires)
Estado: egresado abanderado con el mejor promedio
Certificado: 200 horas de prácticas profesionalizantes correspondientes a la tecnicatura en Técnico en Programación.

3. CAPACIDADES QUE ACREDITA EL CERTIFICADO (texto literal)
El Técnico en Programación está capacitado para analizar, diseñar, desarrollar y mantener programas y componentes de sistemas informáticos. Puede interpretar requerimientos, planificar soluciones, escribir y verificar código, detectar y corregir errores, documentar sus desarrollos y adaptar los programas a nuevas necesidades. Está preparado para trabajar en equipos de desarrollo de software en proyectos tecnológicos y desempeñarse en empresas, instituciones o emprendimientos propios vinculados al desarrollo de sistemas y aplicaciones.

4. SOPORTE Y MANTENIMIENTO
Mantenimiento preventivo y correctivo de PCs y componentes; instalación y configuración de Windows; instalación y actualización de software; diagnóstico y resolución de fallas de hardware y software; respaldo de información; soporte a usuarios de primer nivel; control de insumos informáticos; adaptación de sistemas de gestión existentes; trabajo en turnos rotativos y bajo presión.

5. DESARROLLO Y DATOS
Backend: PHP, MySQL, Python, Node.js, JavaScript, APIs REST.
Frontend: HTML5, CSS3, JavaScript.
Bases de datos: diseño de esquemas, consultas SQL, integridad y optimización.
Cloud: Render, Netlify, GitHub Pages, Firebase, Supabase.
Control de versiones: Git y GitHub (14 repositorios públicos).
Hardware: Arduino Mega, sensores e integración hardware-software.

6. PROYECTOS
15 proyectos en producción: Rotiseria QR, Plataforma de Cursos SyM, Proyecto Natación SMI, S.A.D (Sistema Para Oficinas), Firebase Notas, Nexo Destinos, Sistema Jefa Preceptora, App Meditar, Juego Matias, Le Louvre, Voley y Sistema de Vuelos (Python).

7. EXPERIENCIA LABORAL
Freelancer - Diseño de piezas publicitarias (2025).
Dulce Porción - Pastelería artesanal, Berazategui (2025): atención al cliente, producción, control de insumos y ventas.
Maxikiosko TOMMY - Cadena de kioscos 24 hs, CABA (2024): atención en mostrador, caja, reposición y control de stock.

8. HABILIDADES PERSONALES
Responsable, buena comunicación, predisposición al trabajo en equipo, rápida capacidad de aprendizaje, orientación al cumplimiento de tareas, gestión bajo presión y adaptabilidad.

9. FUENTES
CV 2026 en PDF, diploma.jpeg, certificado.jpeg, links.txt, aa.txt, README.md e index.html.
"""


def escribir_txt(ruta, texto):
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(texto)


def bordear(parrafo):
    """Linea fina debajo del encabezado."""
    ppr = parrafo._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:color"), "B8892F")
    bdr.append(bottom)
    ppr.append(bdr)


def escribir_docx(ruta):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(1.3)
    sec.bottom_margin = Cm(1.3)
    sec.left_margin = Cm(1.6)
    sec.right_margin = Cm(1.6)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(9.2)
    normal.paragraph_format.space_after = Pt(1)
    normal.paragraph_format.line_spacing = 1.06

    lineas = CV.splitlines()

    # Encabezado: nombre a la izquierda, foto pequena a la derecha
    header = doc.add_paragraph()
    header.paragraph_format.space_after = Pt(0)
    header.paragraph_format.tab_stops.add_tab_stop(Cm(16.8), WD_TAB_ALIGNMENT.RIGHT)
    r = header.add_run(lineas[0] + "\t")
    r.bold = True
    r.font.size = Pt(18)
    if os.path.exists(FOTO):
        header.add_run().add_picture(FOTO, width=Cm(2.5))

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(lineas[1])
    r.bold = True
    r.font.size = Pt(10)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    p.add_run(lineas[2] + "\n" + lineas[3]).font.size = Pt(8.7)
    bordear(p)

    for linea in lineas[4:]:
        if not linea.strip():
            continue
        if linea.startswith("## "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(5)
            p.paragraph_format.space_after = Pt(1)
            r = p.add_run(linea[3:])
            r.bold = True
            r.font.size = Pt(10.5)
        elif linea.startswith("- "):
            p = doc.add_paragraph(linea[2:], style="List Bullet")
            p.paragraph_format.space_after = Pt(0)
            for run in p.runs:
                run.font.size = Pt(9.2)
        elif " — " in linea and len(linea) < 80:
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(linea)
            r.bold = True
            r.font.size = Pt(9.5)
        else:
            p = doc.add_paragraph(linea)
            p.paragraph_format.space_after = Pt(0)
            for run in p.runs:
                run.font.size = Pt(9.2)

    doc.save(ruta)


def seguro(texto):
    """Standard fonts de PDF no aceptan algunos caracteres Unicode."""
    return (texto.replace("—", "-").replace("–", "-")
                 .replace("·", "-").replace("“", '"').replace("”", '"'))


def envolver(texto, fuente, size, ancho):
    palabras = seguro(texto).split()
    lineas, actual = [], ""
    for palabra in palabras:
        prueba = (actual + " " + palabra).strip()
        if stringWidth(prueba, fuente, size) <= ancho:
            actual = prueba
        else:
            if actual:
                lineas.append(actual)
            actual = palabra
    if actual:
        lineas.append(actual)
    return lineas or [""]


def escribir_pdf(ruta):
    ancho, alto = A4
    c = canvas.Canvas(ruta, pagesize=A4)
    c.setTitle("Sebastian Beltran - Curriculum")
    c.setAuthor("Sebastian Beltran")
    izq, der = 1.55 * 28.3465, ancho - 1.55 * 28.3465
    estado = {"y": alto - 1.3 * 28.3465}
    ancho_texto = der - izq

    def dibujar(texto, size, negrita=False, antes=0, despues=0, interlinea=None, indent=0):
        estado["y"] -= antes
        fuente = "Helvetica-Bold" if negrita else "Helvetica"
        c.setFont(fuente, size)
        interlinea = interlinea or size * 1.28
        for linea in envolver(texto, fuente, size, ancho_texto - indent):
            if estado["y"] < 1.2 * 28.3465:
                raise RuntimeError("El CV no cabe en una sola pagina")
            c.drawString(izq + indent, estado["y"], linea)
            estado["y"] -= interlinea
        estado["y"] -= despues

    lineas = CV.splitlines()

    # Foto pequena en la esquina superior derecha
    if os.path.exists(FOTO):
        iw, ih = ImageReader(FOTO).getSize()
        w = 2.5 * 28.3465
        h = w * ih / iw
        c.drawImage(FOTO, der - w, estado["y"] - h + 3, width=w, height=h, mask="auto")

    dibujar(lineas[0], 18, negrita=True, despues=2)
    dibujar(lineas[1], 10, negrita=True, despues=5)
    dibujar(lineas[2], 8.7, despues=1)
    dibujar(lineas[3], 8.7, despues=7)
    c.setLineWidth(0.6)
    c.line(izq, estado["y"] + 4, der, estado["y"] + 4)

    for linea in lineas[4:]:
        if not linea.strip():
            continue
        if linea.startswith("## "):
            dibujar(linea[3:], 10.5, negrita=True, antes=7, despues=3)
        elif linea.startswith("- "):
            dibujar("- " + linea[2:], 9.2, interlinea=11.8, indent=6)
        elif " — " in linea and len(linea) < 80:
            dibujar(linea, 9.5, negrita=True, antes=4, despues=1)
        else:
            dibujar(linea, 9.2, interlinea=11.8)

    c.save()


if __name__ == "__main__":
    escribir_txt(os.path.join(BASE, "00_PANORAMA_TECNICO.txt"), PANORAMA)
    escribir_txt(os.path.join(BASE, NOMBRE + ".txt"), CV)
    escribir_docx(os.path.join(BASE, NOMBRE + ".docx"))
    escribir_pdf(os.path.join(ROOT, NOMBRE + ".pdf"))
    print("Generados: panorama, CV.txt, CV.docx y CV.pdf")
