const posts = [
{ titulo:"Intro a JS", categoria:"code", contenido:"Aprendiendo JavaScript..." },
{ titulo:"Mi rutina diaria", categoria:"life", contenido:"Hoy fui al gimnasio..." },
{ titulo:"Novedades IA", categoria:"tech", contenido:"La IA avanza rápido..." },
{ titulo:"Aprender Python", categoria:"code", contenido:"Python es genial..." }
];

const contenedor = document.getElementById("posts");

function renderPosts(filtro="all"){

contenedor.innerHTML="";

posts
.filter(p => filtro==="all" || p.categoria===filtro)
.forEach(post=>{

contenedor.innerHTML+=`
<div class="col-md-6 mb-3">
<div class="card bg-secondary text-light p-3">
<h5>${post.titulo}</h5>
<p>${post.contenido}</p>
<span class="badge bg-success">${post.categoria}</span>
</div>
</div>
`;

});
}

document.querySelectorAll(".categoria")
.forEach(btn=>{
btn.addEventListener("click", ()=>{
renderPosts(btn.dataset.cat);
});
});

renderPosts();


// =====================
// COMENTARIOS
// =====================

const comentarios = [];

function agregarComentario(){

const input = document.getElementById("comentarioInput");
const texto = input.value.trim();

if(!texto) return;

comentarios.push(texto);

renderComentarios();

input.value="";
}

function renderComentarios(){

const lista = document.getElementById("lista-comentarios");
lista.innerHTML="";

comentarios.forEach(c=>{
lista.innerHTML+=`
<li class="list-group-item bg-dark text-light border-secondary">
${c}
</li>`;
});
}
