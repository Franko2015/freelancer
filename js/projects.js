/* Proyectos del portafolio.
   Regla: cada dato debe poder comprobarse en el repositorio (README, package.json, código).
   - featured: true  → aparece en la portada (máximo 4).
   - cat: "web" (aplicaciones y sitios web) o "juego".
   - demo: solo si la URL responde 200. Si deja de funcionar, se quita. */
window.PROJECTS = (function () {
  var G = "https://github.com/Franko2015/";
  var IMG = "assets/img/projects/";
  return [
    {
      slug: "modo-radio", title: "Modo Radio", cat: "web", featured: true,
      img: IMG + "modoradio.webp", imgAlt: "Reproductor de Modo Radio con el logo de la radio y el botón de reproducir",
      tagline: "Sitio oficial y app instalable para una radio online",
      desc: "Reproductor en vivo que funciona en celular, computador y Smart TV. Muestra la canción que está sonando, anota las últimas sonadas en el dispositivo y se instala como app.",
      points: [
        "Rutas de API en Next.js que leen los datos de Icecast en el servidor y entregan el audio por HTTPS",
        "Modo TV a pantalla completa, con navegación por control remoto (flechas, OK y Atrás)",
        "PWA con Service Worker, página sin conexión y controles en la pantalla de bloqueo (Media Session)"
      ],
      tags: ["Next.js 16", "React 19", "TypeScript", "Tailwind 4", "PWA", "Vercel"],
      repo: G + "AppModoRadio", demo: "https://modoradio.vercel.app"
    },
    {
      slug: "codigos-qr", title: "Códigos QR y de barras", cat: "web", featured: true,
      img: IMG + "qr.webp", imgAlt: "Pantalla para crear un código QR o de barras, con la vista previa a la derecha",
      tagline: "Crea, descarga, imprime y guarda códigos QR y de barras",
      desc: "Genera códigos QR y de barras en siete formatos (Code 128, EAN-13, UPC-A y otros), con validación y cálculo automático del dígito de control. Todo se procesa en el dispositivo: no se envía nada a un servidor.",
      points: [
        "Descarga en PNG de alta resolución o SVG, e impresión con número de copias y ancho en cm",
        "Modo inventario que sugiere códigos SKU únicos, y códigos guardados con búsqueda y edición",
        "PWA instalable que funciona sin internet, con SSR, pruebas en Vitest y despliegue con GitHub Actions"
      ],
      tags: ["Angular 22", "TypeScript", "SSR", "PWA", "Vitest"],
      repo: G + "codigos-qr-barras", demo: "https://codigos-qr-barras.vercel.app"
    },
    {
      slug: "radio-jireh", title: "Radio JIREH", cat: "web", featured: true,
      img: IMG + "jireh.webp", imgAlt: "Portada de Radio JIREH 103.5 FM con su nombre en dorado sobre un cielo nocturno",
      tagline: "Sitio y app para una radio FM, con la señal en vivo",
      desc: "Página de una radio cristiana de Argentina con reproductor en vivo, versículo del día, clima local y un área privada para la radio. En el celular se instala como app.",
      points: [
        "Función serverless en Vercel que reenvía la señal SHOUTcast por HTTPS mediante un socket TCP",
        "App con barra inferior, controles en la pantalla de bloqueo y opción de compartir por WhatsApp",
        "Todo se cambia desde un solo archivo de configuración, con una guía de uso para la radio"
      ],
      tags: ["JavaScript", "HTML", "CSS", "Node.js", "PWA", "Vercel"],
      repo: G + "AppJIREH", demo: "https://jireh-1035.vercel.app"
    },
    {
      slug: "abyss-tether", title: "Abyss Tether", cat: "juego", featured: true,
      img: IMG + "abysstether.svg", imgAlt: "Esquema del juego Abyss Tether: Godot 4.3, modo historia de 6 capítulos y versión para Windows",
      tagline: "Juego de exploración submarina con modo historia",
      desc: "Juego 2D para Windows: pilotas una cápsula de rescate en una fosa a 2.400 metros, con física de inercia, sonar y un gancho de remolque. Seis capítulos con cinemáticas, diálogos por radio y bitácoras coleccionables.",
      points: [
        "Pensado para jugar con mando (Xbox o PlayStation), con vibración y asistencia de puntería; teclado como alternativa",
        "Sonar y efectos de pantalla hechos con shaders; peligros como corrientes, minas, fumarolas y anguilas",
        "Taller de mejoras, hasta 3 estrellas por capítulo y partida guardada; se exporta como un único .exe"
      ],
      tags: ["Godot 4.3", "GDScript", "Shaders", "Windows"],
      repo: G + "AbyssTether"
    },
    {
      slug: "tres-en-raya", title: "Tres en raya online", cat: "juego",
      img: IMG + "tictactoe.webp", imgAlt: "Pantalla de inicio de Tres en raya para crear una sala o unirse con un código",
      tagline: "Juego multijugador en tiempo real con salas por código",
      desc: "Creas una sala, compartes el código de cuatro letras y juegas con un amigo desde otro dispositivo, con marcador y chat.",
      points: [
        "Servidor Node.js sin dependencias que sirve la página y sincroniza las salas",
        "Tiempo real con Server-Sent Events (SSE); las jugadas se envían con fetch",
        "El servidor valida turnos y jugadas, y la sesión se mantiene al recargar la página"
      ],
      tags: ["Node.js", "JavaScript", "SSE", "Render"],
      repo: G + "tictactoe-online", demo: "https://tictactoe-online-api-i23j.onrender.com/"
    },
    {
      slug: "shooter-2d", title: "Shooter 2D", cat: "juego",
      img: IMG + "totown.webp", imgAlt: "Menú principal del juego Shooter 2D",
      tagline: "Videojuego de supervivencia en el navegador",
      desc: "Juego de disparos con vista cenital: sobrevive a oleadas de enemigos, sube de nivel, mejora tus habilidades y enfrenta al jefe final en el nivel 10. Programado desde cero, sin motor de juegos.",
      points: [
        "Motor propio modular: bucle de juego, cámara, colisiones y entrada",
        "Mapa generado proceduralmente con biomas, oleadas, mini-jefes y sistema de mejoras",
        "Audio, partículas, partida guardada y tabla de clasificación"
      ],
      tags: ["JavaScript", "Canvas 2D", "Vercel"],
      repo: G + "totown", demo: "https://totown.vercel.app"
    },
    {
      slug: "romayor", title: "Romayor", cat: "web",
      img: IMG + "mitienda.webp", imgAlt: "Portada de la tienda Romayor",
      tagline: "Tienda online de productos de aseo con pedidos por WhatsApp",
      desc: "Sitio de venta para un negocio local de Romeral: catálogo con carrito, cálculo de despacho urbano o rural, pedido mínimo y envío del pedido listo por WhatsApp, además de pago por transferencia.",
      points: [
        "JavaScript puro, sin frameworks: rápido y ligero",
        "SEO, accesibilidad (salto al contenido, ARIA) y carga diferida de imágenes",
        "Sorteo mensual y métricas propias guardadas en el navegador"
      ],
      tags: ["JavaScript", "HTML", "CSS", "SEO", "Vercel"],
      repo: G + "mitienda", demo: "https://mitienda-iota.vercel.app"
    },
    {
      slug: "nutricom", title: "NutriCom", cat: "web",
      img: IMG + "nutricom.webp", imgAlt: "Pantalla de configuración inicial de NutriCom",
      tagline: "Sistema de gestión para nutricionistas",
      desc: "Aplicación para llevar la consulta nutricional completa: fichas de pacientes, consultas, evaluaciones, medidas corporales, planes de alimentación y agenda, con reportes exportables a PDF.",
      points: [
        "Panel con gráficos (Chart.js) y calendario de citas",
        "Calculadora nutricional, base de alimentos y plantillas de dieta",
        "Sesión protegida con guards, datos guardados en el navegador y exportación a PDF"
      ],
      tags: ["Angular 22", "TypeScript", "Tailwind 4", "SSR", "Chart.js", "jsPDF"],
      repo: G + "nutricom", demo: "https://franko2015.github.io/nutricom/"
    },
    {
      slug: "cuaderno-online", title: "Cuaderno Online", cat: "web",
      img: IMG + "cuaderno-online.svg", imgAlt: "Esquema de Cuaderno Online: Angular 21, Google Gemini y Capacitor 8",
      tagline: "Cuaderno de notas con asistente de IA",
      desc: "Aplicación de notas organizada en cuadernos y hojas, con editor de texto y dibujo, vista Markdown y un chatbot que usa la API de Google Gemini.",
      points: [
        "Angular 21 con Tailwind 4, tema claro y oscuro, y diseño responsive",
        "Versión para Android e iOS con Capacitor 8",
        "Imagen Docker con nginx y flujo de GitHub Actions"
      ],
      tags: ["Angular 21", "TypeScript", "Tailwind 4", "Gemini API", "Capacitor", "Docker"],
      repo: G + "Cuaderno-Online"
    }
  ];
})();
