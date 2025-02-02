// HABILIDADES
const habilidades = [
  "Python",
  "Flask",
  "FastAPI",
  "React",
  "Node.js",
  "SQL"
];

const lista = document.getElementById("lista-habilidades");

habilidades.forEach(h=>{
  const li=document.createElement("li");
  li.className="list-group-item bg-dark text-white border-secondary";
  li.textContent=h;
  lista.appendChild(li);
});


// PROYECTOS
const proyectos=[
 {nombre:"App Cripto",descripcion:"Sistema fullstack"},
 {nombre:"API REST",descripcion:"Backend con FastAPI"},
 {nombre:"Dashboard Inflación",descripcion:"Flask + Pandas"}
];

const contenedor=document.getElementById("contenedor-proyectos");

proyectos.forEach(p=>{

 const col=document.createElement("div");
 col.className="col-md-4 mb-3";

 col.innerHTML=`
  <div class="card p-3 h-100">
    <h5>${p.nombre}</h5>
    <p>${p.descripcion}</p>
  </div>
 `;

 contenedor.appendChild(col);
});


// CONTACTO
function mostrarEmail(){
 document.getElementById("email").textContent=
 "contacto@tuportafolio.com";
}
