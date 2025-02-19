const db = require("../dababase.js");

// GET todos
exports.getAllProducts = (req, res) => {
  db.all("SELECT * FROM products", [], (err, rows) => {
    if (err) return res.status(500).json(err);
    res.json(rows);
  });
};

// GET por ID
exports.getProductById = (req, res) => {
  db.get(
    "SELECT * FROM products WHERE id = ?",
    [req.params.id],
    (err, row) => {
      if (err) return res.status(500).json(err);
      if (!row)
        return res.status(404).json({ message: "Producto no encontrado" });

      res.json(row);
    }
  );
};

// POST crear
exports.createProduct = (req, res) => {
  const { name, price } = req.body;

  db.run(
    "INSERT INTO products (name, price) VALUES (?, ?)",
    [name, price],
    function (err) {
      if (err) return res.status(500).json(err);

      res.status(201).json({
        id: this.lastID,
        name,
        price
      });
    }
  );
};

// PUT actualizar
exports.updateProduct = (req, res) => {
  const { name, price } = req.body;

  db.run(
    "UPDATE products SET name=?, price=? WHERE id=?",
    [name, price, req.params.id],
    function (err) {
      if (err) return res.status(500).json(err);

      res.json({ message: "Producto actualizado" });
    }
  );
};

// DELETE eliminar
exports.deleteProduct = (req, res) => {
  db.run(
    "DELETE FROM products WHERE id=?",
    [req.params.id],
    function (err) {
      if (err) return res.status(500).json(err);

      res.json({ message: "Producto eliminado" });
    }
  );
};
