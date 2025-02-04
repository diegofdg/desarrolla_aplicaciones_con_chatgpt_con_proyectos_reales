const express = require("express");
const bodyParser = require("body-parser");
const fs = require("fs");
const path = require("path");

const app = express();
const PORT = 3000;

app.use(bodyParser.urlencoded({ extended: true }));
app.use(express.static("public"));
app.use(express.static("views"));

const DB = "citas.json";


// ======================
// DB SIMPLE JSON
// ======================

function leerCitas() {
    if (!fs.existsSync(DB)) return [];
    return JSON.parse(fs.readFileSync(DB));
}

function guardarCitas(citas) {
    fs.writeFileSync(DB, JSON.stringify(citas, null, 2));
}


// ======================
// RUTAS
// ======================

app.get("/", (req, res) => {
    res.sendFile(path.join(__dirname, "views/index.html"));
});


app.post("/reservar", (req, res) => {

    const { nombre, fecha, hora, servicio } = req.body;

    const citas = leerCitas();

    const nuevaCita = {
        id: Date.now(),
        nombre,
        fecha,
        hora,
        servicio
    };

    citas.push(nuevaCita);
    guardarCitas(citas);

    res.redirect("/confirmacion.html");
});

app.get("/reporte", (req, res) => {

    const citas = leerCitas();

    let tabla = "";

    citas.forEach(c => {
        tabla += `
        <tr>
            <td>${c.id}</td>
            <td>${c.nombre}</td>
            <td>${c.servicio}</td>
            <td>${c.fecha}</td>
            <td>${c.hora}</td>
        </tr>
        `;
    });

    res.send(`
    <!DOCTYPE html>
    <html>
    <head>
        <title>Reporte de Citas</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    </head>

    <body class="bg-dark text-white">

    <div class="container mt-5">

        <h2>Reporte de Citas</h2>

        <a href="/" class="btn btn-secondary mb-3">Volver</a>

        <table class="table table-striped table-dark">

            <tr>
                <th>ID</th>
                <th>Nombre</th>
                <th>Servicio</th>
                <th>Fecha</th>
                <th>Hora</th>
            </tr>

            ${tabla}

        </table>

    </div>

    </body>
    </html>
    `);
});


app.listen(PORT, () => {
    console.log("Servidor corriendo en http://localhost:" + PORT);
});
