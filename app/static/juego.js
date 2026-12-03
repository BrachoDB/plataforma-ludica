(function () {
  const zona = document.getElementById("zona-juego");
  if (!zona) return;

  const actividadId = Number(zona.dataset.actividadId);
  const contenido = document.getElementById("contenido-juego");

  let preguntas = [];
  let indice = 0;
  let aciertos = 0;
  let inicioMs = Date.now();
  let bloqueado = false;

  async function cargarActividad() {
    const res = await fetch(`/api/actividades/${actividadId}/jugar`);
    if (res.status === 401) {
      window.location.href = "/entrar";
      return;
    }
    const datos = await res.json();
    preguntas = datos.preguntas || [];
    inicioMs = Date.now();
    mostrarPregunta();
  }

  function mostrarPregunta() {
    if (indice >= preguntas.length) {
      finalizarActividad();
      return;
    }

    bloqueado = false;
    const pregunta = preguntas[indice];
    contenido.innerHTML = "";

    const progresoEl = document.createElement("p");
    progresoEl.className = "progreso-pregunta";
    progresoEl.textContent = `Pregunta ${indice + 1} de ${preguntas.length}`;

    const enunciadoEl = document.createElement("h2");
    enunciadoEl.textContent = pregunta.enunciado;

    const opcionesEl = document.createElement("div");
    opcionesEl.className = "opciones-pregunta";

    const feedbackEl = document.createElement("div");
    feedbackEl.id = "retroalimentacion";
    feedbackEl.className = "retroalimentacion";

    pregunta.opciones.forEach((opcion) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "boton opcion-btn";
      btn.textContent = opcion;
      btn.addEventListener("click", () => responder(pregunta.id, opcion, feedbackEl));
      opcionesEl.appendChild(btn);
    });

    contenido.appendChild(progresoEl);
    contenido.appendChild(enunciadoEl);
    contenido.appendChild(opcionesEl);
    contenido.appendChild(feedbackEl);
  }

  async function responder(preguntaId, respuesta, feedbackEl) {
    if (bloqueado) return;
    bloqueado = true;

    const res = await fetch(`/api/actividades/${actividadId}/respuestas`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ pregunta_id: preguntaId, respuesta }),
    });
    const datos = await res.json();

    if (datos.correcta) {
      aciertos += 1;
      feedbackEl.textContent = "¡Muy bien!";
      feedbackEl.className = "retroalimentacion correcto";
    } else {
      feedbackEl.textContent = `Respuesta correcta: ${datos.respuesta_correcta}`;
      feedbackEl.className = "retroalimentacion incorrecto";
    }

    const siguienteBtn = document.createElement("button");
    siguienteBtn.type = "button";
    siguienteBtn.className = "boton boton-principal";
    siguienteBtn.textContent = indice + 1 < preguntas.length ? "Siguiente pregunta" : "Finalizar";
    siguienteBtn.addEventListener("click", () => {
      indice += 1;
      mostrarPregunta();
    });
    feedbackEl.appendChild(siguienteBtn);
  }

  async function finalizarActividad() {
    const duracionSegundos = Math.max(1, Math.round((Date.now() - inicioMs) / 1000));
    const res = await fetch("/api/intentos", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        actividad_id: actividadId,
        aciertos,
        total: preguntas.length,
        duracion_segundos: duracionSegundos,
      }),
    });
    const intento = await res.json();

    contenido.innerHTML = "";
    const resumen = document.createElement("div");
    resumen.className = "resumen-final";
    const estrellas = "★".repeat(intento.estrellas || 1);
    resumen.innerHTML = `
      <h2>¡Actividad completada!</h2>
      <p>Lograste <strong>${intento.aciertos}</strong> de <strong>${intento.total}</strong> aciertos (${intento.porcentaje}%).</p>
      <p>Estrellas ganadas en este intento: <strong>${estrellas}</strong></p>
      <a class="boton boton-principal" href="/juego">Volver a las actividades</a>
    `;
    contenido.appendChild(resumen);
  }

  cargarActividad();
})();
