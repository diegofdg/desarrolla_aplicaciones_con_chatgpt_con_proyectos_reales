const socket = io();

$("#enviar").click(function(){

  let mensaje = $("#mensaje").val();
  if(!mensaje) return;

  $("#chat").append(
    `<div class="user">🧑 ${mensaje}</div>`
  );

  $("#chat").append(
    `<div class="bot" id="bot_actual">🤖 </div>`
  );

  socket.emit("mensaje_usuario",
              {mensaje:mensaje});

  $("#mensaje").val("");

});

socket.on("stream_respuesta", function(data){

  $("#bot_actual").append(data.token);

});

socket.on("fin_respuesta", function(){

  $("#bot_actual").removeAttr("id");

});
