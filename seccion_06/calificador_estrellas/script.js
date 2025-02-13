const estrellas = document.querySelectorAll(".estrella");
const contenedor = document.getElementById("estrellas");
const resultado = document.getElementById("resultado");

let puntuacion = 0;

// CLICK → guardar puntuación
estrellas.forEach(estrella => {

  estrella.addEventListener("click", () => {
    puntuacion = estrella.dataset.valor;
    pintarEstrellas(puntuacion);
    resultado.textContent = "Puntuación: " + puntuacion;
  });

  // HOVER → preview temporal
  estrella.addEventListener("mouseover", () => {
    pintarEstrellas(estrella.dataset.valor);
  });

});

// salir del contenedor → restaurar puntuación real
contenedor.addEventListener("mouseleave", () => {
  pintarEstrellas(puntuacion);
});

function pintarEstrellas(valor) {
  estrellas.forEach(e => {
    e.classList.remove("activa");
    if (e.dataset.valor <= valor) {
      e.classList.add("activa");
    }
  });
}
