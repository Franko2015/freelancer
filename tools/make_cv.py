"""Genera los CV en Word (assets/cv/*.docx) y cv.html desde una sola fuente de datos.

Formato pensado para ATS (sistemas de selección):
- Una sola columna, sin tablas, imágenes, cuadros de texto ni encabezados/pies con datos.
- Títulos de sección estándar y fechas con el mismo formato (MM/AAAA).
- Logros con la fórmula XYZ: "Logré [X], medido por [Y], haciendo [Z]".
  Solo se usan cifras reales; si no hay cifra, se deja el logro sin inventarla.

Uso: python tools/make_cv.py   (requiere: pip install python-docx)
"""
from html import escape
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent

NAME = "Franco Millanes Araya"
CONTACT = "Romeral, Curicó, Región del Maule, Chile | +56 9 9811 0665 | francoding.dev@gmail.com"
LINKS = "GitHub: github.com/Franko2015 | Portafolio: franko2015.github.io/freelancer | LinkedIn: linkedin.com/in/franco-millanes-araya-a69b2342b"
AVAIL = ("Abierto a nuevos desafíos | Remoto o presencial en el Maule y zonas cercanas "
         "(Talca, Molina, Rancagua, Santiago según condiciones) | Vehículo propio")

# ---------------------------------------------------------------- Experiencia
AURORA = {
    "title": "Soporte TI", "org": "Aurora Australis S.A.", "place": "Teno, Región del Maule (presencial)",
    "dates": "10/2026 – Actualidad",
    "bullets": [
        "Mejoro la solución de los problemas de la empresa y ayudo a evitar que se repitan el próximo año, aportando "
        "al sistema informático de incidencias y cumpliendo los KPIs definidos por la empresa.",
        "Resuelvo incidencias de los usuarios en el lugar donde ocurren, dando soporte presencial directamente en la planta.",
        "Mejoro la respuesta de los equipos informáticos que se usan en la operación diaria de la planta.",
    ],
}
RANCO = {
    "title": "Técnico de Soporte TI", "org": "Ranco Cherries", "place": "Chimbarongo, Región de O'Higgins (presencial)",
    "dates": "09/2026 – 10/2026",
    "bullets": ["Soporte técnico e infraestructura de tecnologías de la información en jornada completa."],
}
TIBOX_SUPPORT = {
    "title": "Ingeniero de Soporte TI", "org": "Tibox Chile", "place": "", "dates": "04/2024 – 03/2026",
    "bullets": [
        "Resolví 5 o más tickets diarios de clientes empresariales, con tiempo de respuesta de 1 hora en emergencias, "
        "atendiendo incidentes por sistema de tickets, correo y teléfono.",
        "Mantuve la continuidad operativa de servidores, redes y servicios críticos de clientes empresariales "
        "mediante monitoreo con Zabbix y administración de Fortinet y VMware.",
        "Gestioné usuarios, permisos y servicios en Windows Server, Active Directory, Azure, Microsoft 365, VPN y escritorios remotos.",
        "Reduje tareas manuales repetitivas al automatizarlas con scripts de PowerShell.",
        "Mejoré la trazabilidad y la base de conocimiento del equipo documentando las soluciones aplicadas "
        "y escalando a tiempo los eventos críticos.",
    ],
}
TIBOX_DEV = {
    **TIBOX_SUPPORT,
    "bullets": [
        TIBOX_SUPPORT["bullets"][0],
        "Administré Windows Server, Active Directory, Azure y Microsoft 365, y monitoreé servidores con Zabbix "
        "para mantener la continuidad de servicios críticos.",
        TIBOX_SUPPORT["bullets"][3],
    ],
}
APFRUT = {
    "title": "Digitador y administrador del sistema de trazabilidad", "org": "APFRUT (packing de cerezas)", "place": "",
    "dates": "11/2023 – 01/2024",
    "bullets": [
        "Aseguré la trazabilidad de la fruta procesada por la máquina de selección UNITEC de cerezas, registrando "
        "productores, proveedores, cantidad de fruta recibida y kilos procesados.",
        "Propuse mejoras para reducir ineficiencias del proceso a partir del control de los tiempos de vaciado "
        "y de la cuantificación de los recursos utilizados.",
        "Coordiné con equipos técnicos y operativos del área de informática.",
    ],
}
NOVA = {
    "title": "Secretario Administrativo y soporte técnico", "org": "Sociedad de Telecomunicaciones Novavisión SpA", "place": "",
    "dates": "01/2018 – 02/2022",
    "bullets": [
        "Llevé hasta su cierre los requerimientos técnicos de clientes de TV cable e internet, registrándolos, "
        "dándoles seguimiento y derivándolos a las áreas técnicas.",
        "Atendí consultas de clientes y los orienté comercialmente según sus necesidades.",
        "Realicé mantenimiento básico de routers y soporte operativo junto a las áreas técnicas.",
    ],
}

EDUCATION = [
    {"title": "Ingeniero en Informática", "org": "INACAP", "dates": "Titulado en 2025",
     "bullets": ["Proyecto de título: ERP completo con asistente de inteligencia artificial que consulta la base de datos "
                 "en lenguaje natural y ayuda a detectar errores o fallas."]},
    {"title": "Analista Programador", "org": "INACAP, sede Curicó", "dates": "Titulado en 2022",
     "bullets": ["Proyecto de título: sistema web para gestionar eventos (cumpleaños, educativos y recreativos) y el control de sus asistentes."]},
]

# ---------------------------------------------------------------- Proyectos (comprobables en cada repo)
PROJECTS = [
    ("Radio JIREH", "Resolví el bloqueo de audio por contenido mixto de una radio FM creando una función serverless en Vercel "
     "que reenvía la señal SHOUTcast por HTTPS; sitio y app instalable (PWA). JavaScript, Node.js.",
     "jireh-1035.vercel.app", "github.com/Franko2015/AppJIREH"),
    ("Modo Radio", "Construí el sitio oficial y la app instalable de una radio online que funciona en celular, PC y Smart TV, "
     "con rutas de API que leen Icecast en el servidor y modo TV navegable con control remoto. Next.js 16, React 19, TypeScript, Tailwind.",
     "modoradio.vercel.app", "github.com/Franko2015/AppModoRadio"),
    ("Códigos QR y de barras", "Desarrollé una PWA que genera códigos QR y de barras en 7 formatos y funciona sin internet, "
     "con SSR, pruebas en Vitest y despliegue automático con GitHub Actions. Angular 22, TypeScript.",
     "codigos-qr-barras.vercel.app", "github.com/Franko2015/codigos-qr-barras"),
    ("Tres en raya online", "Programé un juego multijugador en tiempo real con salas por código usando un servidor Node.js "
     "sin dependencias y Server-Sent Events, con validación de jugadas en el servidor.",
     "tictactoe-online-api-i23j.onrender.com", "github.com/Franko2015/tictactoe-online"),
    ("NutriCom", "Sistema de gestión para nutricionistas: pacientes, consultas, medidas, planes de alimentación, agenda "
     "y reportes en PDF. Angular, TypeScript, Tailwind, Chart.js.",
     "franko2015.github.io/nutricom", "github.com/Franko2015/nutricom"),
    ("Abyss Tether", "Juego 2D de exploración submarina en Godot 4.3 con modo historia de 6 capítulos, soporte de mando "
     "y exportación a un único .exe para Windows. GDScript, shaders.",
     None, "github.com/Franko2015/AbyssTether"),
]

# ---------------------------------------------------------------- Versiones
SUPPORT = {
    "file": "CV_Franco_Millanes_Soporte_TI.docx",
    "headline": "Soporte TI | Infraestructura | Mesa de ayuda | Gestión de incidencias",
    "profile": (
        "Ingeniero en Informática con más de 2 años de experiencia en soporte TI e infraestructura. Actualmente trabajo "
        "como Soporte TI en Aurora Australis, donde atiendo a los usuarios directamente en la planta y aporto al sistema "
        "de incidencias trabajando con los KPIs de la empresa. En Tibox Chile resolví 5 o más tickets diarios con respuesta "
        "de 1 hora en emergencias, administrando Windows Server, Active Directory, Azure y Microsoft 365. También desarrollo "
        "aplicaciones web, lo que me permite automatizar y mejorar procesos. Busco nuevos desafíos, remoto o presencial "
        "en el Maule y alrededores."
    ),
    "skills": [
        ("Soporte y gestión de incidencias", "Gestión de incidencias con KPIs, sistema de tickets, mesa de ayuda (Help Desk), "
         "soporte presencial en planta, soporte telefónico y remoto, escalamiento, documentación técnica"),
        ("Infraestructura y sistemas", "Windows Server, Active Directory (avanzado), Azure (intermedio), Microsoft 365 (intermedio), "
         "Linux (intermedio), VMware, Docker (avanzado)"),
        ("Redes y seguridad", "Fortinet, VPN, escritorio remoto (RDP), routers, redes (básico)"),
        ("Monitoreo y automatización", "Zabbix, PowerShell, MySQL (intermedio), SQL"),
        ("Desarrollo", "PHP (avanzado), TypeScript (avanzado), JavaScript, Angular, Node.js, Git y GitHub"),
        ("Habilidades blandas", "Servicio al usuario, análisis y resolución de problemas, trabajo en equipo, "
         "comunicación clara con usuarios no técnicos"),
    ],
    "jobs": [AURORA, RANCO, TIBOX_SUPPORT, APFRUT, NOVA],
    "projects": PROJECTS[:3],
    "projects_title": "PROYECTOS DE DESARROLLO",
}
DEV = {
    "file": "CV_Franco_Millanes_Desarrollador.docx",
    "headline": "Desarrollador Full-Stack | TypeScript | Angular | Next.js | Node.js | PHP",
    "profile": (
        "Ingeniero en Informática y desarrollador web full-stack (TypeScript, Angular, Next.js, Node.js, PHP y MySQL). "
        "Tengo 9 proyectos con código público, 7 de ellos con demo en vivo, entre ellos aplicaciones instalables (PWA), "
        "una función serverless que transmite audio por HTTPS y un juego multijugador en tiempo real. Mi experiencia en "
        "soporte TI, actualmente en Aurora Australis, me hace construir pensando en quien usa el sistema y en cómo se "
        "despliega y se mantiene. Busco nuevos desafíos como desarrollador, remoto o presencial en el Maule y alrededores."
    ),
    "skills": [
        ("Frontend", "TypeScript (avanzado), Angular (intermedio), Next.js, React, JavaScript, HTML5, CSS3, Tailwind CSS, "
         "Vue.js, aplicaciones web progresivas (PWA), diseño responsivo"),
        ("Backend", "PHP (avanzado), Node.js y Express (intermedio), APIs REST, JWT, funciones serverless, Server-Sent Events, SSR"),
        ("Bases de datos", "MySQL (intermedio), SQL, diseño de bases de datos"),
        ("DevOps y herramientas", "Docker (avanzado), Git, GitHub, GitHub Actions, Vercel, Railway, Render, GitHub Pages, "
         "Linux (intermedio), PowerShell, Vitest"),
        ("Otros", "Godot (GDScript), Kotlin (básico), C# (básico), integración de Google Gemini API"),
        ("Infraestructura", "Active Directory (avanzado), Azure, Microsoft 365, Windows Server"),
    ],
    "jobs": [AURORA, RANCO, TIBOX_DEV, APFRUT, NOVA],
    "projects": PROJECTS,
    "projects_title": "PROYECTOS (CÓDIGO PÚBLICO EN GITHUB)",
}

INK = RGBColor(0x1C, 0x19, 0x17)
MUTED = RGBColor(0x44, 0x40, 0x3C)


def bottom_border(paragraph):
    p_pr = paragraph._p.get_or_add_pPr()
    borders = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    for k, v in {"w:val": "single", "w:sz": "6", "w:space": "1", "w:color": "A8A29E"}.items():
        bottom.set(qn(k), v)
    borders.append(bottom)
    p_pr.append(borders)


def para(doc, text="", size=10.5, bold=False, color=INK, space_after=2, style=None):
    p = doc.add_paragraph(style=style)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(0)
    if text:
        r = p.add_run(text)
        r.bold = bold
        r.font.size = Pt(size)
        r.font.color.rgb = color
    return p


def heading(doc, text):
    p = para(doc, text.upper(), size=11.5, bold=True, space_after=4)
    p.paragraph_format.space_before = Pt(10)
    bottom_border(p)


def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(1.5)
    r = p.add_run(text)
    r.font.size = Pt(10.5)
    r.font.color.rgb = INK


def job_line(doc, j):
    parts = [j["title"], j["org"]] + ([j["place"]] if j.get("place") else []) + [j["dates"]]
    p = para(doc, space_after=1)
    p.paragraph_format.space_before = Pt(5)
    r = p.add_run(parts[0])
    r.bold = True
    r.font.size = Pt(11)
    r = p.add_run(" | " + " | ".join(parts[1:]))
    r.font.size = Pt(10.5)
    r.font.color.rgb = MUTED


def build_docx(v):
    doc = Document()
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(27.94), Cm(21.59)  # carta
    sec.left_margin = sec.right_margin = Cm(1.9)
    sec.top_margin = sec.bottom_margin = Cm(1.6)
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    normal.font.size = Pt(10.5)
    doc.core_properties.title = f"CV {NAME}"
    doc.core_properties.author = NAME
    doc.core_properties.language = "es-CL"

    p = para(doc, NAME, size=20, bold=True, space_after=0)
    p = para(doc, v["headline"], size=12, bold=True, color=MUTED, space_after=4)
    para(doc, CONTACT, space_after=0)
    para(doc, LINKS, size=10, space_after=0)
    para(doc, AVAIL, size=10, color=MUTED, space_after=2)

    heading(doc, "Perfil profesional")
    para(doc, v["profile"], space_after=2).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    heading(doc, "Experiencia laboral")
    for j in v["jobs"]:
        job_line(doc, j)
        for b in j["bullets"]:
            bullet(doc, b)

    heading(doc, v["projects_title"])
    for name, text, demo, repo in v["projects"]:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(1.5)
        r = p.add_run(name + ": ")
        r.bold = True
        r.font.size = Pt(10.5)
        links = (f" Demo: {demo} |" if demo else "") + f" Código: {repo}"
        r = p.add_run(text + links)
        r.font.size = Pt(10.5)

    heading(doc, "Habilidades técnicas")
    for label, text in v["skills"]:
        p = para(doc, space_after=1.5)
        r = p.add_run(label + ": ")
        r.bold = True
        r.font.size = Pt(10.5)
        r = p.add_run(text)
        r.font.size = Pt(10.5)

    heading(doc, "Educación")
    for e in EDUCATION:
        job_line(doc, {**e, "place": ""})
        for b in e["bullets"]:
            bullet(doc, b)

    out = ROOT / "assets" / "cv" / v["file"]
    doc.save(out)
    print("ok", out.relative_to(ROOT))


# ---------------------------------------------------------------- cv.html (versión general)
def h(s):
    return escape(s, quote=True)


def html_jobs(jobs):
    out = []
    for j in jobs:
        meta = " · ".join(x for x in [j["org"], j.get("place", ""), j["dates"]] if x)
        lis = "".join(f"<li>{h(b)}</li>" for b in j["bullets"])
        out.append(f'  <div class="cv-job"><h3>{h(j["title"])}</h3><div class="org">{h(meta)}</div>\n    <ul class="b">{lis}</ul></div>')
    return "\n".join(out)


def build_html():
    profile = (
        "Ingeniero en Informática con más de 2 años de experiencia en soporte TI e infraestructura y desarrollador web "
        "full-stack. Actualmente trabajo como Soporte TI en Aurora Australis, donde atiendo a los usuarios en planta y aporto "
        "al sistema de incidencias trabajando con los KPIs de la empresa. En Tibox Chile resolví 5 o más tickets diarios con "
        "respuesta de 1 hora en emergencias. Tengo 9 proyectos con código público, 7 con demo en vivo (TypeScript, Angular, "
        "Next.js, Node.js, PHP). Busco nuevos desafíos como soporte TI o desarrollador, remoto o presencial en el Maule y alrededores."
    )
    skills = [
        ("Soporte e incidencias", "Gestión de incidencias con KPIs, sistema de tickets, mesa de ayuda, soporte presencial en planta, "
         "soporte remoto, escalamiento, documentación técnica"),
        ("Infraestructura", "Windows Server, Active Directory (avanzado), Docker (avanzado), Azure (intermedio), Microsoft 365 (intermedio), "
         "Linux (intermedio), VMware, Fortinet, VPN, Zabbix, PowerShell, redes (básico)"),
        ("Desarrollo", "PHP (avanzado), TypeScript (avanzado), Angular (intermedio), Node.js y Express (intermedio), MySQL (intermedio), "
         "Next.js, React, JavaScript, Tailwind CSS, PWA, APIs REST, JWT, Git, GitHub Actions, Kotlin y C# (básico)"),
    ]
    jobs = [AURORA, RANCO, TIBOX_SUPPORT, APFRUT, NOVA]
    projects = "\n".join(
        f'    <li><b>{h(n)}</b>: {h(t)} '
        + (f'<a href="https://{h(d)}">Demo</a> · ' if d else "")
        + f'<a href="https://{h(r)}">Código</a></li>'
        for n, t, d, r in PROJECTS
    )
    edu = html_jobs([{**e, "place": ""} for e in EDUCATION])
    skills_html = "\n".join(f'  <p class="skills-line"><b>{h(a)}:</b> {h(b)}</p>' for a, b in skills)
    tpl = (ROOT / "tools" / "cv_template.html").read_text(encoding="utf-8")
    html = (tpl.replace("{{PROFILE}}", h(profile))
               .replace("{{SKILLS}}", skills_html)
               .replace("{{JOBS}}", html_jobs(jobs))
               .replace("{{PROJECTS}}", projects)
               .replace("{{EDUCATION}}", edu))
    (ROOT / "cv.html").write_text(html, encoding="utf-8")
    print("ok cv.html")


if __name__ == "__main__":
    build_docx(SUPPORT)
    build_docx(DEV)
    build_html()
