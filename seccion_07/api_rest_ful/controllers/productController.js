let products = require("../data/products");

// GET todos
exports.getAllProducts = (req, res) => {
  res.json(products);
};

// GET por ID
exports.getProductById = (req, res) => {
  const product = products.find(p => p.id == req.params.id);

  if (!product) {
    return res.status(404).json({ message: "Producto no encontrado" });
  }

  res.json(product);
};

// POST crear
exports.createProduct = (req, res) => {
  const { name, price } = req.body;

  const newProduct = {
    id: products.length + 1,
    name,
    price
  };

  products.push(newProduct);
  res.status(201).json(newProduct);
};

// PUT actualizar
exports.updateProduct = (req, res) => {
  const product = products.find(p => p.id == req.params.id);

  if (!product) {
    return res.status(404).json({ message: "Producto no encontrado" });
  }

  product.name = req.body.name || product.name;
  product.price = req.body.price || product.price;

  res.json(product);
};

// DELETE eliminar
exports.deleteProduct = (req, res) => {
  products = products.filter(p => p.id != req.params.id);
  res.json({ message: "Producto eliminado" });
};
