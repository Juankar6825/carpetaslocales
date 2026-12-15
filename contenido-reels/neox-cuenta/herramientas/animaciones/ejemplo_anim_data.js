// Ejemplo: la muestra de 10 s aprobada por Juankar el 13 de diciembre de 2026.
// Copia este archivo como anim_data.js en la carpeta de trabajo y cambia los textos.
// Tiempos en segundos. "fin" es cuando la pieza termina de salir.
// En los textos, *palabra* sale en naranja. En tarjeta y pasos, "|" es un salto de línea.
window.ANIM = {
  dur: 10,                      // duración total en segundos
  fondo: "neox_vertical.png",   // imagen desenfocada de fondo, o "transparente" para ponerlo encima de un vídeo
  piezas: [
    { tipo: "rotulo", inicio: 0.2, fin: 3.5, icono: "rayo", titulo: "Manifiestas lo que *toleras*", sub: "no lo que pides" },
    { tipo: "tarjeta", inicio: 3.3, fin: 6.7, foto: "neox_vertical.png", arriba: "el capítulo 1 de", titulo: "El Gran|Manifestador", etiqueta: "para ti", grande: "Gratis", trasera: "02" },
    { tipo: "destello", inicio: 4.3, fin: 6.7, x: 820, y: 420 },
    { tipo: "pasos", inicio: 6.6, marca: 7.9, items: [
        { icono: "lupa", texto: "Mira lo que|toleras" },
        { icono: "mensaje", texto: "Dilo en|voz alta" },
        { icono: "rayo", texto: "Hazlo|hoy" } ] },
    { tipo: "estado", inicio: 6.6, fin: 8.7, texto: "preparando tu capítulo…" },
    { tipo: "llamada", inicio: 8.6, arriba: "Si quieres el capítulo 1", texto: "Comenta *LIBRO*" }
  ]
};
