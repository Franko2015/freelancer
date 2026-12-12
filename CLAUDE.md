# Portafolio de Franco Millanes Araya

Sitio estático (HTML + CSS + JS sin build) publicado con GitHub Pages en https://franko2015.github.io/freelancer/.

## Estructura

- `index.html`: portada (trabajo actual, 4 proyectos destacados, habilidades, resumen de experiencia, contacto).
- `proyectos/index.html`: ficha completa de todos los proyectos, con filtros (aplicaciones web / juegos). Cada ficha tiene ancla `#slug`.
- `experiencia/index.html`: experiencia laboral, educación y habilidades con nivel.
- `cv.html`: CV imprimible. **Se genera** con `python tools/make_cv.py` desde `tools/cv_template.html`; no editarlo a mano.
- `assets/cv/*.docx`: CV en Word para ATS (Soporte TI y Desarrollador), generados por el mismo script (`pip install python-docx`).
- `css/main.css`, `js/main.js`: estilos y lógica compartidos. Las subpáginas usan `<body data-root="../">` para resolver rutas.
- `js/projects.js`: arreglo `PROJECTS` con todos los proyectos (`featured: true` = aparece en la portada, máximo 4).
- `assets/img/projects/`: capturas reales (`.webp`, 1200×750) y portadas de arquitectura (`.svg`).
- `tools/make_covers.py`: genera las portadas SVG de proyectos sin demo en línea (`python tools/make_covers.py <slug>`).
- `sitemap.xml`: actualizar si se agrega una página.
- `docs/referencias.md`: portafolios de referencia y principios de diseño.
- `.claude/skills/`: skills de diseño instaladas (taste-skill, redesign-skill, ui-ux-pro-max, impeccable).
- `.claude/agents/`: subagentes del proyecto.

## Reglas

1. **No inventar.** Cada afirmación sobre un proyecto debe poder comprobarse en su repo (README, `package.json`, código). Si no se puede comprobar, no se escribe.
2. **Datos reales de contacto:** correo `francoding.dev@gmail.com`, teléfono +56 9 9811 0665, Romeral, Curicó (Maule).
3. **Nada de datos de terceros** en capturas o textos (correos, nombres de clientes, números). Revisar cada captura antes de publicarla.
4. **Solo enlaces vivos.** Antes de agregar una demo, comprobar que responde con 200. Si deja de funcionar, quitar el enlace.
5. **Idioma:** español de Chile, tono cercano y profesional.
6. **Accesibilidad:** contraste AA, navegación con teclado, `alt` en imágenes, respetar `prefers-reduced-motion`.
7. **Rendimiento:** imágenes en WebP o SVG, `loading="lazy"` bajo el primer pliegue, sin librerías innecesarias.

## Cómo probar

```bash
python -m http.server 8000
```

Luego abrir http://localhost:8000. Para capturas de verificación se puede usar Edge en modo headless (`msedge --headless=new --screenshot=...`).

## Para agregar un proyecto

1. Leer el repo y anotar lo comprobable (stack, funciones, despliegue).
2. Conseguir una captura real de la demo o generar una portada con `tools/make_covers.py`.
3. Agregar la entrada en `PROJECTS` (`js/projects.js`) con `slug`, `cat`, `tagline`, `desc`, 3 `points`, `tags`, `repo` y `demo` (si responde 200).
4. Si es de los mejores o más recientes, marcarlo `featured: true` y quitar la marca a otro (máximo 4).
5. Si corresponde, agregarlo a `PROJECTS` en `tools/make_cv.py` y regenerar los CV.
6. Probar en escritorio y móvil.

## CV (ATS + fórmula XYZ)

Los logros siguen la fórmula XYZ: "Logré [X], medido por [Y], haciendo [Z]". Solo se usan cifras reales; si falta la cifra, el logro se escribe sin ella (no se inventa).
