const db = require("../database");

// listar posts
exports.index = (req, res) => {
  db.all("SELECT * FROM posts", [], (err, rows) => {
    res.render("index", { posts: rows });
  });
};

// mostrar uno
exports.show = (req, res) => {
  db.get("SELECT * FROM posts WHERE id=?", [req.params.id], (err, row) => {
    res.render("show", { post: row });
  });
};

// formulario nuevo
exports.newForm = (req, res) => {
  res.render("new");
};

// crear
exports.create = (req, res) => {
  const { title, content } = req.body;

  db.run(
    "INSERT INTO posts (title, content) VALUES (?,?)",
    [title, content],
    () => res.redirect("/")
  );
};

// formulario editar
exports.editForm = (req, res) => {
  db.get("SELECT * FROM posts WHERE id=?", [req.params.id], (err, row) => {
    res.render("edit", { post: row });
  });
};

// actualizar
exports.update = (req, res) => {
  const { title, content } = req.body;

  db.run(
    "UPDATE posts SET title=?, content=? WHERE id=?",
    [title, content, req.params.id],
    () => res.redirect("/")
  );
};

// eliminar
exports.delete = (req, res) => {
  db.run("DELETE FROM posts WHERE id=?", [req.params.id], () => {
    res.redirect("/");
  });
};
