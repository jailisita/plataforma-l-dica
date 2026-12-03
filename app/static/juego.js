(() => {
  const zona = document.getElementById("zona-juego");
  if (!zona) return;

  const actividadId = Number(zona.dataset.actividadId);
  const estadoEl = document.getElementById("estado-pregunta");
  const enunciadoEl = document.getElementById("enunciado-pregunta");
  const opcionesEl = document.getElementById("opciones-pregunta");
  const retroEl = document.getElementById("retroalimentacion");
  const btnSiguiente = document.getElementById("btn-siguiente");

  let preguntas = [];
  let indice = 0;
  let aciertos = 0;
  const inicioMs = Date.now();

  function mostrarPregunta() {
    const p = preguntas[indice];
    estadoEl.textContent = `Pregunta ${indice + 1} de ${preguntas.length}`;
    enunciadoEl.textContent = p.enunciado;
    retroEl.textContent = "";
    btnSiguiente.style.display = "none";
    opcionesEl.innerHTML = "";

    p.opciones.forEach((opcion) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "boton";
      btn.textContent = opcion;
      btn.addEventListener("click", () => enviarRespuesta(p.id, opcion));
      opcionesEl.appendChild(btn);
    });
  }

  async function enviarRespuesta(preguntaId, respuesta) {
    const botones = opcionesEl.querySelectorAll("button");
    botones.forEach((b) => { b.disabled = true; });

    const resp = await fetch(`/api/actividades/${actividadId}/respuestas`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ pregunta_id: preguntaId, respuesta }),
    });
    const datos = await resp.json();
    if (datos.correcta) {
      aciertos += 1;
      retroEl.textContent = "¡Muy bien!";
      retroEl.style.color = "var(--turquesa)";
    } else {
      retroEl.textContent = `Respuesta correcta: ${datos.respuesta_correcta}`;
      retroEl.style.color = "var(--coral)";
    }
    btnSiguiente.textContent = indice + 1 < preguntas.length ? "Siguiente" : "Finalizar";
    btnSiguiente.style.display = "block";
  }

  async function finalizar() {
    const duracion = Math.max(1, Math.round((Date.now() - inicioMs) / 1000));
    const resp = await fetch("/api/intentos", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        actividad_id: actividadId,
        aciertos,
        total: preguntas.length,
        duracion_segundos: duracion,
      }),
    });
    const intento = await resp.json();
    estadoEl.textContent = "¡Actividad terminada!";
    enunciadoEl.textContent = `Aciertos: ${intento.aciertos} de ${intento.total} (${intento.porcentaje}%)`;
    opcionesEl.innerHTML = "";
    btnSiguiente.style.display = "none";

    const progResp = await fetch("/api/progreso");
    if (progResp.ok) {
      const prog = await progResp.json();
      const ganadas = (prog.misiones || []).filter((m) => m.insignia).map((m) => m.nombre);
      if (ganadas.length > 0) {
        retroEl.textContent = `¡Insignia ganada en: ${ganadas.join(", ")}!`;
        retroEl.style.color = "var(--morado)";
      } else {
        retroEl.textContent = "";
      }
    } else {
      retroEl.textContent = "";
    }
  }

  btnSiguiente.addEventListener("click", () => {
    indice += 1;
    if (indice < preguntas.length) {
      mostrarPregunta();
    } else {
      finalizar();
    }
  });

  fetch(`/api/actividades/${actividadId}/jugar`)
    .then((r) => r.json())
    .then((datos) => {
      preguntas = datos.preguntas || [];
      if (preguntas.length > 0) {
        mostrarPregunta();
      } else {
        estadoEl.textContent = "Esta actividad no tiene preguntas.";
      }
    });
})();
