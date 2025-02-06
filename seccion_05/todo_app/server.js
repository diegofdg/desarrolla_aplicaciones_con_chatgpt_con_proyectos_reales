const express = require("express");
const bodyParser = require("body-parser");
const path = require("path");

const tareasRoutes = require("./routes/tareas");

const app = express();

app.set("view engine", "ejs");

app.use(bodyParser.urlencoded({ extended: true }));
app.use(express.static("public"));

app.use("/", tareasRoutes);

app.listen(3000, () => {
    console.log("Servidor corriendo en http://localhost:3000");
});
