const express = require("express");
const router = express.Router();
const db = require("../database");

// LISTAR
router.get("/", (req, res) => {
    db.all("SELECT * FROM tareas", (err, tareas) => {
        res.render("index", { tareas });
    });
});

// AGREGAR
router.post("/agregar", (req, res) => {
    const { titulo } = req.body;

    db.run(
        "INSERT INTO tareas(titulo) VALUES(?)",
        [titulo],
        () => res.redirect("/")
    );
});

// COMPLETAR
router.get("/completar/:id", (req, res) => {
    db.run(
        "UPDATE tareas SET completada=1 WHERE id=?",
        [req.params.id],
        () => res.redirect("/")
    );
});

// ELIMINAR
router.get("/eliminar/:id", (req, res) => {
    db.run(
        "DELETE FROM tareas WHERE id=?",
        [req.params.id],
        () => res.redirect("/")
    );
});

module.exports = router;
