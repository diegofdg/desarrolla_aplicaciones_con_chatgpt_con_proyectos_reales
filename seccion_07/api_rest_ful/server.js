const express = require("express");
const productRoutes = require("./routes/productRoutes");

const app = express();
const PORT = 3000;

// middleware para JSON
app.use(express.json());

// rutas
app.use("/api/products", productRoutes);

// ruta base
app.get("/", (req, res) => {
  res.json({ message: "API REST funcionando 🚀" });
});

app.listen(PORT, () => {
  console.log(`Servidor corriendo en http://localhost:${PORT}`);
});
