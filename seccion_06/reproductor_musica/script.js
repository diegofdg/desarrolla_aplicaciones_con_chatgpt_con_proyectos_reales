const fileInput = document.getElementById("fileInput");
const audioPlayer = document.getElementById("audioPlayer");
const playlistUI = document.getElementById("playlist");

const playBtn = document.getElementById("playBtn");
const pauseBtn = document.getElementById("pauseBtn");
const nextBtn = document.getElementById("nextBtn");
const prevBtn = document.getElementById("prevBtn");

let playlist = [];
let currentIndex = 0;

// 👉 Agregar canciones SIN borrar las anteriores
fileInput.addEventListener("change", (e) => {
  const newSongs = Array.from(e.target.files);

  newSongs.forEach(song => playlist.push(song));

  renderPlaylist();

  // si es la primera vez cargamos la primera
  if (playlist.length > 0 && !audioPlayer.src) {
    loadSong(0);
  }

  // reset input para poder cargar mismos archivos otra vez
  fileInput.value = "";
});

function renderPlaylist() {
  playlistUI.innerHTML = "";

  playlist.forEach((file, index) => {
    const li = document.createElement("li");
    li.className = "list-group-item list-group-item-action";
    li.textContent = `${index + 1}. ${file.name}`;

    li.addEventListener("click", () => {
      loadSong(index);
      audioPlayer.play();
    });

    playlistUI.appendChild(li);
  });
}

function loadSong(index) {
  currentIndex = index;
  const fileURL = URL.createObjectURL(playlist[index]);
  audioPlayer.src = fileURL;
}

// controles
playBtn.addEventListener("click", () => audioPlayer.play());
pauseBtn.addEventListener("click", () => audioPlayer.pause());

nextBtn.addEventListener("click", () => {
  if (currentIndex < playlist.length - 1) {
    loadSong(currentIndex + 1);
    audioPlayer.play();
  }
});

prevBtn.addEventListener("click", () => {
  if (currentIndex > 0) {
    loadSong(currentIndex - 1);
    audioPlayer.play();
  }
});

// autoplay siguiente
audioPlayer.addEventListener("ended", () => {
  if (currentIndex < playlist.length - 1) {
    loadSong(currentIndex + 1);
    audioPlayer.play();
  }
});
