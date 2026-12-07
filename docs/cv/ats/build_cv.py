#!/usr/bin/env python3
"""Genera los PDF del CV ATS (ES/EN) a partir de contenido en este archivo.

Uso (desde la raiz del repo):
    pip install playwright && playwright install chromium
    python docs/cv/ats/build_cv.py

Salida: public/cv/CV_Lorenzo_Roca_ES.pdf y public/cv/CV_Lorenzo_Roca_EN.pdf
Diseno: replica el CV_FINAL_ATS (Calibri/Carlito, azul marino, texto seleccionable).
"""
import base64, html, pathlib, re
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PHOTO = "data:image/jpeg;base64," + base64.b64encode((HERE / "profile.jpg").read_bytes()).decode()

COMMON = dict(
    name="LORENZO ROCA",
    contact_line="Flor Amarillo, Valencia, Carabobo, Venezuela · 0412-4661379 · lorenzoroca333@gmail.com",
    links=[("linkedin.com/in/lorenzo-roca-131391190", "https://linkedin.com/in/lorenzo-roca-131391190"),
           ("github.com/Burmistrov4", "https://github.com/Burmistrov4"),
           ("lorenzoroca.vercel.app", "https://lorenzoroca.vercel.app")],
)

ES = dict(
    lang="es", title="Curriculum Vitae - Lorenzo Roca",
    headline="Estudiante de Análisis de Sistemas &nbsp;|&nbsp; Desarrollo de Software &nbsp;|&nbsp; Soporte TI",
    sections=[
        ("RESUMEN PROFESIONAL", [("p",
            "Estudiante de 5.º semestre de Análisis de Sistemas en el IUTEPI, con experiencia técnica construida desde 2021: soporte y mantenimiento de equipos de forma independiente y el desarrollo de cuatro proyectos de software reales — una plataforma logística desplegada y en uso, un sistema de gestión académica para el INCES con base de datos y pruebas, un sistema de ferretería y una plataforma de préstamos. Trabajo con Python, TypeScript, React, Next.js, FastAPI, PostgreSQL/MySQL, Git y despliegue, además de diagnóstico de equipos, sistemas operativos y redes. Busco mi primera oportunidad laboral formal. Disponibilidad inmediata, presencial o remota.")]),
        ("EXPERIENCIA TÉCNICA Y PROYECTOS", [
            ("entry", "Soporte Técnico y Mantenimiento de Hardware", "Proyectos independientes", "2021 – Presente", [
                "Diagnóstico y mantenimiento de computadoras y laptops: revisión de componentes, fallas de hardware y software, mantenimiento preventivo.",
                "Instalación y configuración de sistemas operativos y ajustes según las necesidades del usuario.",
                "Atención a usuarios y aplicación de diagnóstico estructurado para identificar causas antes de corregir."]),
            ("entry", "Sistema de Gestión Académica (INCES LMS)", "Proyecto de grado, IUTEPI", "2026 – Presente", [
                "LMS y sistema de gestión para el CFS Nacional de Soldadura Rafael Urdaneta (INCES La Isabelica), desarrollado de forma individual, de punta a punta, con supervisión académica mínima.",
                "Stack: Flutter/Dart, API Node.js/TypeScript (Fastify + Zod), Supabase/PostgreSQL con RLS y triggers, Supabase Auth (JWT) y Cloudflare R2 con URLs prefirmadas.",
                "Pruebas automatizadas de frontend, backend y base de datos; contrato OpenAPI 3.1 generado desde los esquemas; migraciones SQL versionadas."]),
            ("entry", "Plataforma de Gestión Logística (Vzla Cargo Hub)", "Proyecto independiente", "2026", [
                "Plataforma web de cotización de envíos marítimos y aéreos, desplegada y en uso.",
                "Frontend Next.js/TypeScript y backend Python/FastAPI con Supabase; lógica de fletes por peso, volumen y reglas de couriers; validaciones y pruebas."]),
            ("entry", "Gestión de Reservas y Préstamos de Tecnología (TechLoan)", "Proyecto académico, Programación III", "2026", [
                "Plataforma de reservas y préstamos de recursos tecnológicos con panel de indicadores, historial y registro de auditoría.",
                "Python/Flask 3.1 con SQLite3 y Jinja2; seguridad con scrypt, token CSRF y permisos por rol; arquitectura por capas y pruebas de integración."]),
            ("entry", "Sistema de Gestión para Ferretería (Adrialga)", "Proyecto académico, Análisis de Sistemas II", "2026", [
                "Módulos de POS, caja, inventario y proveedores; transacciones, pruebas y documentación por fases.",
                "Frontend Flutter; backend Node.js/Express con Prisma sobre MySQL; microservicio Python/FastAPI."]),
        ]),
        ("FORMACIÓN ACADÉMICA", [
            ("row", "Análisis de Sistemas", "IUTEPI (Instituto Universitario de Tecnología)", "5.º semestre, en curso"),
            ("row", "Bachiller en Ciencias", "U.E. Ana María Campos", "2018")]),
        ("FORMACIÓN COMPLEMENTARIA", [("bullets", [
            "Ensamblaje de Computadoras y Redes Informáticas — Instituto Keys (6 meses).",
            "Computación Básica — Centro de Contadores (4 meses).",
            "Operador de Montacargas — INFORPROIN (16 horas).",
            "Panadería Doméstica — INCES (4 meses)."])]),
        ("EXPERIENCIA ADICIONAL", [("p", "<b>Trabajo por temporadas en finca/parcela familiar:</b> actividades agrícolas y mantenimiento general. Habilidades transferibles: disciplina, cumplimiento de horarios y trabajo bajo condiciones exigentes.")]),
        ("COMPETENCIAS CLAVE", [("kv", [
            ("Desarrollo", "Python, TypeScript, JavaScript, C#, HTML, CSS, React, Next.js, Flutter/Dart"),
            ("Backend y APIs", "FastAPI, Node.js, Fastify, Express, APIs REST, OpenAPI, autenticación con JWT"),
            ("Datos", "PostgreSQL, MySQL, SQLite, Supabase (RLS), Prisma, SQL, modelado de datos"),
            ("Soporte TI", "diagnóstico de hardware, ensamblaje de PC y laptops, mantenimiento preventivo, Windows, Linux, redes informáticas, atención a usuarios"),
            ("Herramientas y operativas", "Git, GitHub, Vercel, Microsoft Office, Excel, operación de montacargas, control de inventarios, documentación técnica"),
            ("Idiomas", "Español (nativo) — Inglés (B2, conversacional y técnico)")])]),
        ("DISPONIBILIDAD", [("p", "Disponibilidad inmediata. Presencial, híbrido o remoto. Abierto a jornada completa, media jornada, contrato, prácticas y posiciones temporales.")]),
    ])

EN = dict(
    lang="en", title="Curriculum Vitae - Lorenzo Roca",
    headline="Systems Analysis Student &nbsp;|&nbsp; Software Development &nbsp;|&nbsp; IT Support",
    sections=[
        ("PROFESSIONAL SUMMARY", [("p",
            "5th-semester Systems Analysis student at IUTEPI with hands-on technical experience built since 2021: independent PC/laptop support and maintenance, plus four real software projects — a logistics platform deployed and in use, an academic management system for INCES with a database and automated tests, a hardware-store management system and an equipment-loan platform. I work with Python, TypeScript, React, Next.js, FastAPI, PostgreSQL/MySQL, Git and deployment, as well as hardware diagnostics, operating systems and networking. Looking for my first formal job opportunity. Available immediately, on-site, hybrid or remote.")]),
        ("TECHNICAL EXPERIENCE & PROJECTS", [
            ("entry", "IT Support & Hardware Maintenance", "Independent projects", "2021 – Present", [
                "Diagnosis and maintenance of computers and laptops: component checks, hardware and software faults, preventive maintenance.",
                "Installation and configuration of operating systems and adjustments to each user's needs.",
                "User support and structured diagnosis to identify root causes before fixing."]),
            ("entry", "Academic Management System (INCES LMS)", "Capstone project, IUTEPI", "2026 – Present", [
                "LMS and management system for the Rafael Urdaneta National Welding Center (INCES La Isabelica), built solo, end to end, with minimal academic supervision.",
                "Stack: Flutter/Dart, Node.js/TypeScript API (Fastify + Zod), Supabase/PostgreSQL with RLS and triggers, Supabase Auth (JWT) and Cloudflare R2 with presigned URLs.",
                "Automated frontend, backend and database tests; OpenAPI 3.1 contract generated from schemas; versioned SQL migrations."]),
            ("entry", "Logistics Management Platform (Vzla Cargo Hub)", "Independent project", "2026", [
                "Web platform for sea and air freight quotes, deployed and in use.",
                "Next.js/TypeScript frontend and Python/FastAPI backend with Supabase; freight logic by weight, volume and courier rules; validations and tests."]),
            ("entry", "Technology Reservation & Loan Management (TechLoan)", "Academic project, Programming III", "2026", [
                "Reservation and loan platform for technology resources with a metrics dashboard, history and audit log.",
                "Python/Flask 3.1 with SQLite3 and Jinja2; scrypt password hashing, CSRF tokens and role-based permissions; layered architecture and integration tests."]),
            ("entry", "Hardware Store Management System (Adrialga)", "Academic project, Systems Analysis II", "2026", [
                "POS, cash register, inventory and supplier modules; transactions, tests and phased documentation.",
                "Flutter frontend; Node.js/Express backend with Prisma on MySQL; Python/FastAPI microservice."]),
        ]),
        ("EDUCATION", [
            ("row", "Systems Analysis", "IUTEPI (University Institute of Technology)", "5th semester, in progress"),
            ("row", "High School Diploma (Sciences)", "U.E. Ana María Campos", "2018")]),
        ("ADDITIONAL TRAINING", [("bullets", [
            "PC Assembly & Computer Networking — Instituto Keys (6 months).",
            "Basic Computing — Centro de Contadores (4 months).",
            "Forklift Operator — INFORPROIN (16 hours).",
            "Home Bakery — INCES (4 months)."])]),
        ("ADDITIONAL EXPERIENCE", [("p", "<b>Seasonal work on a family farm:</b> agricultural tasks and general maintenance. Transferable skills: discipline, punctuality and working under demanding conditions.")]),
        ("KEY SKILLS", [("kv", [
            ("Development", "Python, TypeScript, JavaScript, C#, HTML, CSS, React, Next.js, Flutter/Dart"),
            ("Backend & APIs", "FastAPI, Node.js, Fastify, Express, REST APIs, OpenAPI, JWT authentication"),
            ("Data", "PostgreSQL, MySQL, SQLite, Supabase (RLS), Prisma, SQL, data modeling"),
            ("IT Support", "hardware diagnostics, PC and laptop assembly, preventive maintenance, Windows, Linux, networking, user support"),
            ("Tools & operations", "Git, GitHub, Vercel, Microsoft Office, Excel, forklift operation, inventory control, technical documentation"),
            ("Languages", "Spanish (native) — English (B2, conversational and technical)")])]),
        ("AVAILABILITY", [("p", "Available immediately. On-site, hybrid or remote. Open to full-time, part-time, contract, internships and temporary positions.")]),
    ])

CSS = """
@page { size: Letter; margin: 0.55in 0.65in 0.5in 0.65in; }
* { box-sizing: border-box; }
body { font-family: Carlito, Calibri, 'Liberation Sans', sans-serif; font-size: 10pt; line-height: 1.25; color: #111; margin: 0; }
.head { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 14pt; }
h1 { font-size: 22pt; color: #1F3864; margin: 0 0 3pt; letter-spacing: .3pt; line-height: 1.1; }
.headline { color: #44546A; font-weight: 700; font-size: 10.5pt; margin-bottom: 4pt; }
.contact { font-size: 9pt; }
.links { font-size: 9pt; margin-top: 2pt; font-weight: 700; color: #2F5597; }
.links a { color: #2F5597; text-decoration: none; }
.photo { width: 0.98in; height: 1.34in; object-fit: cover; flex: none; margin-left: 12pt; }
h2 { font-size: 10.5pt; color: #1F3864; border-bottom: 0.75pt solid #8EAADB; padding-bottom: 1pt; margin: 11pt 0 5pt; letter-spacing: .2pt; break-after: avoid; }
p { margin: 0 0 3pt; }
.entry { margin-bottom: 6pt; break-inside: avoid; }
.line { display: flex; justify-content: space-between; align-items: baseline; }
.line .t { font-weight: 700; } .line .d { font-weight: 700; color: #44546A; font-size: 9.5pt; white-space: nowrap; padding-left: 8pt; }
ul { margin: 1pt 0 0; padding-left: 13pt; list-style: disc; } li { margin: 0 0 1.5pt; padding-left: 1pt; }
.kv { margin: 0 0 2pt; } .kv b { color: #2F5597; }
"""

def render(d):
    out = []
    for title, blocks in d["sections"]:
        out.append(f"<h2>{html.escape(title)}</h2>")
        for b in blocks:
            k = b[0]
            if k == "p": out.append(f"<p>{b[1]}</p>")
            elif k == "bullets": out.append("<ul>" + "".join(f"<li>{html.escape(x)}</li>" for x in b[1]) + "</ul>")
            elif k == "kv": out += [f'<p class="kv"><b>{html.escape(a)}:</b> {html.escape(v)}</p>' for a, v in b[1]]
            elif k == "row":
                out.append(f'<div class="line entry" style="margin-bottom:3pt"><span><span class="t">{html.escape(b[1] and b[1])}</span> — {html.escape(b[2])}</span><span class="d">{html.escape(b[3])}</span></div>')
            elif k == "entry":
                _, t, sub, date, buls = b
                out.append(f'<div class="entry"><div class="line"><span><span class="t">{html.escape(t)}</span> — {html.escape(sub)}</span><span class="d">{html.escape(date)}</span></div><ul>' + "".join(f"<li>{html.escape(x)}</li>" for x in buls) + "</ul></div>")
    links = " · ".join(f'<a href="{u}">{html.escape(t)}</a>' for t, u in COMMON["links"])
    return f"""<!doctype html><html lang="{d['lang']}"><head><meta charset="utf-8"><title>{d['title']}</title><style>{CSS}</style></head><body>
<div class="head"><div><h1>{COMMON['name']}</h1><div class="headline">{d['headline']}</div><div class="contact">{html.escape(COMMON['contact_line'])}</div><div class="links">{links}</div></div><img class="photo" src="{PHOTO}" alt="Lorenzo Roca"></div>
{''.join(out)}</body></html>"""

if __name__ == "__main__":
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page()
        for d, name in ((ES, "ES"), (EN, "EN")):
            h = render(d)
            (HERE / f"cv_{name}.html").write_text(h, encoding="utf-8")
            pg.set_content(h, wait_until="load")
            dst = ROOT / "public" / "cv" / f"CV_Lorenzo_Roca_{name}.pdf"
            pg.pdf(path=str(dst), format="Letter", print_background=True, prefer_css_page_size=True)
            print("OK", dst)
        br.close()
