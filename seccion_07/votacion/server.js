const express = require("express");
const http = require("http");
const { Server } = require("socket.io");

const app = express();
const server = http.createServer(app);
const io = new Server(server);

app.use(express.static("public"));

let polls = [];

// conexiones websocket
io.on("connection", (socket) => {
  console.log("Usuario conectado");

  // enviar encuestas actuales
  socket.emit("pollsUpdated", polls);

  // crear encuesta
  socket.on("createPoll", (poll) => {
    poll.id = Date.now();
    poll.options = poll.options.map(opt => ({
      text: opt,
      votes: 0
    }));

    polls.push(poll);
    io.emit("pollsUpdated", polls);
  });

  // votar
  socket.on("vote", ({ pollId, optionIndex }) => {
    const poll = polls.find(p => p.id === pollId);

    if (poll) {
      poll.options[optionIndex].votes++;
      io.emit("pollsUpdated", polls);
    }
  });
});

server.listen(3000, () => {
  console.log("Servidor en http://localhost:3000");
});
