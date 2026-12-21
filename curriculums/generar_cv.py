# -*- coding: utf-8 -*-
"""
Genera, de forma reproducible:
  00_PANORAMA_TECNICO.txt
  Sebastian_Beltran_CV_Sanatorio_Modelo.txt
  Sebastian_Beltran_CV_Sanatorio_Modelo.docx  (ATS: una sola columna, sin tablas)

Fuente de los datos: CV 2026 en PDF, links.txt, aa.txt, README.md,
diploma.jpeg, certificado.jpeg y foto cv.jpeg.
"""
import os
import re

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

BASE = os.path.dirname(os.path.abspath(__file__))
FOTO = os.path.join(BASE, "foto cv.jpeg")

PANORAMA = """SEBASTIAN BELTRAN - PANORAMA DE COMPETENCIAS TECNICAS
Fuente de verdad para armar todos los CVs (actualizado 21/12/2026)

1. IDENTIDAD Y CONTACTO
Nombre completo: Sebastian Beltran (Beltran Bedoya, Sebastian)
DNI: 96.409.477
Celular: 11 5049-8432
WhatsApp: +54 9 11 3643-3699
Correo: sebastianbeltranbedoya@gmail.com
LinkedIn: https://www.linkedin.com/in/sebastian-beltran-44b551401/
GitHub: https://github.com/sebasbel2007
Portfolio: https://sebasbel2007.github.io/Portfolio/
Ubicacion: Maritimo, Berazategui - Buenos Aires, Argentina

2. FORMACION TECNICA ARGENTINA
Titulo: Tecnico en Programacion
Escuela: Escuela de Educacion Secundaria Tecnica N 5 (E.E.S.T. N 5), Berazategui,
Provincia de Buenos Aires
Estado: Egresado abanderado con el mejor promedio
Promedio general: 9.17
Orientacion segun membrete institucional: Informatica y Construcciones
Certificado: Practicas profesionalizantes de 200 horas de duracion, correspondiente
a la tecnicatura en Tecnico en Programacion.

3. LO QUE ACREDITA EXACTAMENTE EL CERTIFICADO (texto literal)
"El Tecnico en Programacion esta capacitado para analizar, disenar, desarrollar y
mantener programas y componentes de sistemas informaticos. Puede interpretar
requerimientos, planificar soluciones, escribir y verificar codigo, detectar y
corregir errores, documentar sus desarrollos y adaptar los programas a nuevas
necesidades. Esta preparado para trabajar en equipos de desarrollo de software en
proyectos tecnologicos y desempenarse en empresas, instituciones o emprendimientos
propios vinculados al desarrollo de sistemas y aplicaciones."
Nota: el original dice "plantificar soluciones"; se normaliza a "planificar".

4. SOPORTE IT Y MANTENIMIENTO (perfil que solicita Sanatorio Modelo)
- Mantenimiento preventivo y correctivo de equipos informaticos y componentes.
- Diagnostico y resolucion de fallas de hardware y software.
- Instalacion y configuracion de sistemas operativos Windows.
- Instalacion, actualizacion y configuracion de software y aplicaciones.
- Respaldo y recuperacion basica de informacion.
- Atencion y soporte tecnico a usuarios de primer nivel, con comunicacion clara.
- Control de insumos informaticos y orden del puesto de trabajo.
- Mantenimiento y adaptacion de sistemas de gestion ya existentes (turnos, stock,
  gestion de cursos, gestion de oficinas, historias clinicas: ver proyectos).
- Trabajo bajo presion y en turnos rotativos (experiencia en kiosco 24 hs).

5. DESARROLLO DE SOFTWARE Y DATOS
Backend: PHP, MySQL, Python, Node.js (JavaScript), APIs REST.
Frontend: HTML5, CSS3, JavaScript.
Bases de datos: diseno de esquemas, consultas SQL, integridad de datos,
optimizacion de consultas.
Cloud y despliegue: Render, Netlify, GitHub Pages, Firebase, Supabase.
Control de versiones: Git y GitHub (14 repositorios publicos).
Seguridad: autenticacion, roles y credenciales en aplicaciones de demostracion.
Electronica y hardware: Arduino Mega, sensores e integracion hardware-software;
4 proyectos de gran escala que integran hardware y software.

6. PROYECTOS (15 en produccion)
Con servidor (Render): Rotiseria QR, Plataforma de Cursos SyM (mas diagrama de
casos de uso), Proyecto Natacion SMI (mas lista de materiales), S.A.D - Sistema
Para Oficinas (proyecto final, repositorio privado por datos sensibles).
Estaticos: Firebase Notas, Nexo Destinos (reserva de vuelos, Netlify), Sistema
Jefa Preceptora (mas manual de uso).
Personales: App Meditar, Juego Matias, Museo (Le Louvre), Voley, Sistema de
Vuelos (Python).
Todos con aplicacion en vivo y repositorio publico, salvo S.A.D.

7. EXPERIENCIA LABORAL (transferible al puesto de sanatorio)
Freelancer - Diseno de piezas publicitarias (2025): trato directo con clientes y
adaptacion de disenos a necesidades comerciales.
Dulce Porcion - Pasteleria artesanal, Berazategui (2025): atencion personalizada,
toma de pedidos, organizacion de la produccion, control de insumos, ventas y
entregas.
Maxikiosko TOMMY - Cadena de kioscos 24 hs, CABA (2024): atencion en mostrador en
turnos rotativos, manejo de caja, reposicion de mercaderia, control de stock y
mantenimiento del orden del local.

8. HABILIDADES Y ACTITUD
Enfoque en la logica pura, la estructuracion de algoritmos y la integridad de los
datos.Precision tecnica: prefiere optimizar una consulta SQL o estructurar una
jerarquia de clases antes que trabajar en interfaces visuales.Mas de 3 anos de
formacion constante en programacion y electronica.Control de hardware (Arduino
Mega), logica de backend (PHP/Python/MySQL), UI/UX y storytelling tecnico,
colaboracion y sinergia, gestion bajo presion, adaptabilidad excelente.

9. PALABRAS CLAVE PARA FILTROS ATS
Espanol: tecnico en programacion, soporte tecnico, soporte IT, mantenimiento de PCs,
mantenimiento preventivo, mantenimiento correctivo, instalacion de Windows,
instalacion de software, resolucion de fallas, hardware, software, bases de datos,
MySQL, PHP, Python, JavaScript, Node.js, HTML5, CSS3, Git, GitHub, Firebase,
Supabase, APIs REST, sistemas de gestion, atencion al cliente, turnos rotativos,
trabajo en equipo, abanderado, mejor promedio.
English: IT support, desktop support, technical maintenance, Windows installation,
troubleshooting, hardware, software installation, database, PHP, MySQL, Python,
JavaScript, Node.js, Git, REST API, customer service, teamwork.

10. FUENTES DE LOS DATOS
CV_Sebastian_Beltran_2026.pdf (contacto, experiencia, promedio 9.17 y abanderado),
diploma.jpeg (titulo de Tecnico en Programacion), certificado.jpeg (200 horas y
capacidades), aa.txt (enfoque y habilidades), links.txt y README.md (proyectos),
index.html (LinkedIn y WhatsApp).
"""

CV = """# SEBASTIAN BELTRAN
## TECNICO EN PROGRAMACION | SOPORTE IT Y MANTENIMIENTO DE SISTEMAS
Celular: 11 5049-8432 | Correo: sebastianbeltranbedoya@gmail.com
LinkedIn: https://www.linkedin.com/in/sebastian-beltran-44b551401/ | GitHub: https://github.com/sebasbel2007
Ubicacion: Maritimo, Berazategui - Buenos Aires, Argentina | DNI: 96.409.477
Portfolio: https://sebasbel2007.github.io/Portfolio/

## RESUMEN PROFESIONAL
Tecnico en Programacion egresado abanderado con el mejor promedio de la Escuela de
Educacion Secundaria Tecnica N 5 de Berazategui (promedio general 9.17). Certificado
con 200 horas de practicas profesionalizantes, con capacitacion para analizar, disenar,
desarrollar y mantener programas y componentes de sistemas informaticos. Perfil mixto:
por un lado soporte tecnico y mantenimiento preventivo y correctivo de PCs, instalacion
y configuracion de Windows y software; por otro, desarrollo y mantenimiento de sistemas
de gestion (turnos, stock, oficinas) con PHP, MySQL, Python y JavaScript. Experiencia
previa en atencion al cliente, caja, control de stock y trabajo en turnos rotativos.
Disponibilidad para integrarse al area de informatica del sanatorio en tareas de
mantenimiento, soporte a usuarios y desarrollo de software institucional.

## FORMACION ACADEMICA
Tecnico en Programacion - Egresado abanderado con el mejor promedio
Escuela de Educacion Secundaria Tecnica N 5, Berazategui - 2026
Promedio general: 9.17. Orientacion: Informatica y Construcciones.

Certificado de Practicas Profesionalizantes - 200 horas de duracion
Tecnicatura en Tecnico en Programacion - Escuela de Educacion Secundaria Tecnica N 5,
Berazategui.
- El Tecnico en Programacion esta capacitado para analizar, disenar, desarrollar y mantener programas y componentes de sistemas informaticos.
- Puede interpretar requerimientos, planificar soluciones, escribir y verificar codigo, detectar y corregir errores, documentar sus desarrollos y adaptar los programas a nuevas necesidades.
- Esta preparado para trabajar en equipos de desarrollo de software en proyectos tecnologicos y desempenarse en empresas, instituciones o emprendimientos propios vinculados al desarrollo de sistemas y aplicaciones.

Cursos: Platzi - Python, HTML5, CSS, Gestion de Base de Datos.

## EXPERIENCIA LABORAL
Diseno de piezas publicitarias - Freelancer | 2025
- Diseno de flyers y piezas graficas para redes sociales.
- Trabajo con clientes de manera independiente y adaptacion de disenos segun necesidades comerciales.

Atencion al cliente y Produccion - Dulce Porcion, pasteleria artesanal | Berazategui - 2025
- Atencion personalizada al cliente y toma de pedidos.
- Organizacion de la produccion y control de insumos.
- Gestion basica de ventas y entregas.

Atencion al cliente - Maxikiosko TOMMY, cadena de kioscos 24 hs | CABA - 2024
- Atencion al cliente en mostrador en turnos rotativos.
- Manejo de caja y ventas al por menor.
- Reposicion de mercaderia y control de stock.
- Mantenimiento del orden del local.

## HABILIDADES TECNICAS
Soporte y mantenimiento: mantenimiento preventivo y correctivo de PCs, instalacion y
configuracion de Windows, instalacion y actualizacion de software, diagnostico y
resolucion de fallas de hardware y software, respaldo de informacion, soporte a
usuarios de primer nivel, control de insumos informaticos.
Desarrollo: PHP, MySQL, Python, JavaScript, Node.js, HTML5, CSS3, APIs REST, Firebase,
Supabase, Git y GitHub.
Bases de datos: diseno de esquemas, consultas SQL, integridad de datos y optimizacion.
Hardware: Arduino Mega, sensores e integracion entre hardware y software.
Gestion: sistemas de turnos, stock, cursos y oficinas desarrollados por el candidato.

## PROYECTOS DESTACADOS
S.A.D - Sistema Para Oficinas: sistema de gestion para oficinas (proyecto final, repositorio privado por datos sensibles).
Plataforma de Cursos SyM: plataforma web con servidor, login, roles y base de datos, publicada en Render.
Proyecto Natacion SMI: sistema de gestion con servidor y lista de materiales asociada.
Sistema Jefa Preceptora: aplicacion de gestion institucional con manual de uso.
Rotiseria QR: sistema de pedidos con credenciales por rol (admin, cajero, cocina).
Total: 15 proyectos en produccion, 14 repositorios publicos.

## PORTFOLIO Y REFERENCIAS
Portfolio web: https://sebasbel2007.github.io/Portfolio/
GitHub: https://github.com/sebasbel2007
LinkedIn: https://www.linkedin.com/in/sebastian-beltran-44b551401/

## HABILIDADES PERSONALES
Responsable, buena comunicacion, predisposicion al trabajo en equipo, rapida capacidad
de aprendizaje, orientacion al cumplimiento de tareas, gestion bajo presion y
adaptabilidad excelente.

## PALABRAS CLAVE
Tecnico en programacion; soporte IT; soporte tecnico; mantenimiento de PCs;
mantenimiento preventivo; mantenimiento correctivo; instalacion de Windows;
instalacion de software; resolucion de fallas; hardware; software; MySQL; PHP;
Python; JavaScript; Node.js; HTML5; CSS3; Git; GitHub; Firebase; Supabase; APIs REST;
sistemas de gestion; atencion al cliente; turnos rotativos; abanderado; mejor promedio.
IT support; desktop support; Windows installation; troubleshooting; database.
"""


# El borrador se escribio sin tildes para evitar problemas de codificacion;
# se normaliza al espanol correcto antes de generar los archivos.
PALABRAS = {
    "tecnico": "técnico", "tecnicas": "técnicas", "programacion": "programación",
    "tecnica": "técnica", "educacion": "educación", "diseno": "diseño",
    "informatica": "informática", "informaticos": "informáticos", "codigo": "código",
    "esta": "está", "desempenarse": "desempeñarse", "tecnologicos": "tecnológicos",
    "gestion": "gestión", "practicas": "prácticas", "duracion": "duración",
    "titulo": "título", "ubicacion": "ubicación", "maritimo": "marítimo",
    "atencion": "atención", "produccion": "producción", "pasteleria": "pastelería",
    "organizacion": "organización", "graficas": "gráficas",
    "reposicion": "reposición", "mercaderia": "mercadería",
    "instalacion": "instalación", "configuracion": "configuración",
    "actualizacion": "actualización", "resolucion": "resolución",
    "informacion": "información", "optimizacion": "optimización",
    "autenticacion": "autenticación", "demostracion": "demostración",
    "electronica": "electrónica", "integracion": "integración",
    "natacion": "natación", "publicos": "públicos", "clinicas": "clínicas",
    "comunicacion": "comunicación", "predisposicion": "predisposición",
    "rapida": "rápida", "orientacion": "orientación", "presion": "presión",
    "espanol": "español", "diagnostico": "diagnóstico", "logica": "lógica",
    "precision": "precisión", "jerarquia": "jerarquía", "anos": "años",
    "formacion": "formación", "estaticos": "estáticos",
    "adaptacion": "adaptación", "area": "área",
    "disenar": "diseñar", "capacitacion": "capacitación",
    "disenos": "diseños", "segun": "según", "porcion": "porción",
    "basica": "básica", "practico": "práctico",
}


def acentuar(texto):
    for mal, bien in PALABRAS.items():
        texto = re.sub(r"\b" + mal + r"\b", bien, texto)
        texto = re.sub(r"\b" + mal.capitalize() + r"\b", bien.capitalize(), texto)
        texto = re.sub(r"\b" + mal.upper() + r"\b", bien.upper(), texto)
    return texto


def limpiar(linea):
    """Saca los marcadores de formato para la version .txt."""
    if linea.startswith("# "):
        return linea[2:]
    if linea.startswith("## "):
        return linea[3:]
    if linea.startswith("- "):
        return "- " + linea[2:]
    return linea


def escribir_txt(ruta, contenido):
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(contenido)


def escribir_docx(ruta, contenido):
    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = Cm(1.6)
    sec.bottom_margin = Cm(1.6)
    sec.left_margin = Cm(1.9)
    sec.right_margin = Cm(1.9)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10)
    normal.paragraph_format.space_after = Pt(2)

    if os.path.exists(FOTO):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p.add_run().add_picture(FOTO, width=Cm(3.0))

    for linea in contenido.splitlines():
        if not linea.strip():
            continue
        if linea.startswith("# "):
            p = doc.add_paragraph()
            r = p.add_run(linea[2:])
            r.bold = True
            r.font.size = Pt(18)
            p.paragraph_format.space_after = Pt(0)
        elif linea.startswith("## "):
            p = doc.add_paragraph()
            r = p.add_run(linea[3:])
            r.bold = True
            r.font.size = Pt(11)
            p.paragraph_format.space_before = Pt(7)
            p.paragraph_format.space_after = Pt(2)
        elif linea.startswith("- "):
            p = doc.add_paragraph(linea[2:], style="List Bullet")
            p.paragraph_format.space_after = Pt(0)
        else:
            p = doc.add_paragraph(linea)
            p.paragraph_format.space_after = Pt(1)

    doc.save(ruta)


if __name__ == "__main__":
    panorama = acentuar(PANORAMA)
    cv = acentuar(CV)
    escribir_txt(os.path.join(BASE, "00_PANORAMA_TECNICO.txt"), panorama)
    cv_txt = "\n".join(limpiar(l) for l in cv.splitlines())
    escribir_txt(os.path.join(BASE, "Sebastian_Beltran_CV_Sanatorio_Modelo.txt"), cv_txt)
    escribir_docx(os.path.join(BASE, "Sebastian_Beltran_CV_Sanatorio_Modelo.docx"), cv)
    print("Generados: panorama TXT, CV TXT y CV DOCX")
